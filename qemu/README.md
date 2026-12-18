# qemu/ — SageMath Linux VM (QEMU, Windows host) build notes

Status: **built & verified** (2026-12-18).

## Layout

- `downloads/` — upstream inputs: `ubuntu-24.04-cloudimg.img` (Ubuntu 24.04.5 LTS cloud image), `qemu-w64-setup.exe` (QEMU for Windows 20261213)
- `win64-qemu/` — QEMU for Windows installation (qemu-system-x86_64.exe, qemu-img.exe, `share/` BIOS/firmware)
- `vm/` — the working VM: `sage.qcow2` (uncompressed work disk), `cidata.iso` (cloud-init NoCloud seed), `user-data`/`meta-data`, `id_sage` (SSH key), scripts (`start_vm.ps1`, `vmrun.py`, `ssh_test.py`), `serial.log`
- `dist/` — final deliverable: `sage-10.10.qcow2` (zstd-compressed qcow2), `run-sage-qemu.bat`, `README.md`, plus `win64-qemu/` copy for the 7z archive

## Build summary (what was done)

1. **Inputs**: QEMU for Windows from qemu.weilnetz.de; Ubuntu 24.04 cloud image (qcow2, 3.5 GB virtual) → copied to `vm/sage.qcow2`, `qemu-img resize` → 20 GB.
2. **cloud-init seed** (`vm/user-data`, `vm/meta-data`, `vm/cidata.iso`): user `ubuntu` with SSH key, sudo; creates NoCloud seed ISO with volume label CIDATA (pycdlib, no Rock Ridge).
3. **Boot** (QEMU TCG, no KVM needed):
   `qemu-system-x86_64 -accel tcg,thread=multi -smp 4 -m 2048 -drive file=sage.qcow2,if=virtio,format=qcow2 -drive file=cidata.iso,media=cdrom,readonly=on -netdev user,id=n0,hostfwd=tcp:127.0.0.1:2222-:22 -device virtio-net-pci,netdev=n0 -display none -serial file:serial.log -monitor none -L share`
   (see `vm/start_vm.ps1`; TCG boot took ~100–170 s).
4. **Install Sage** inside VM (via SSH, paramiko):
   - created 4 GB swapfile (`/swapfile`),
   - downloaded micromamba 2.10.0 → `~/bin/micromamba`,
   - `micromamba create -y -p /home/ubuntu/sage -c conda-forge sage` → SageMath 10.10 (Python 3.14.11, GAP 4.15.1, ...). Took ~1.5 h under TCG.
   - verified: `~/sage/bin/sage --version` → 10.10; `factor(123456)` → 2^6*3*643; `SymmetricGroup(4).order()` → 24.
5. **Auto-login / auto-Sage**:
   - `/etc/systemd/system/serial-getty@ttyS0.service.d/autologin.conf` and `getty@tty1.service.d/autologin.conf` →
     `ExecStart=-/sbin/agetty --autologin ubuntu --keep-baud 115200,38400,9600 - $TERM`
   - `~/.profile` (and `~/.bash_profile`) block: on ttyS0/tty1 → `export TERM=dumb; sage` (i.e. the login shell becomes the Sage prompt).
   - `usermod -s /bin/bash ubuntu` (cloud image default shell was `/bin/sh`), `~/.bashrc` adds `~/sage/bin` to PATH.
6. **Cleanup**: `micromamba clean --all -y`, apt clean, remove logs; `sudo poweroff`.
7. **Compress**: `qemu-img convert -c -O qcow2 -o compression_type=zstd vm/sage.qcow2 dist/sage-10.10.qcow2`
8. **Package**: `dist/win64-qemu/` + `dist/sage-10.10.qcow2` + `run-sage-qemu.bat` + `README.md` → 7z volumes (≤1.9 GB each) → GitHub release.

## Notes

- The VM ships SageMath **10.10** — the newest Linux x86_64 prebuilt Sage available (conda-forge, 2026-12).
  11.0rc0 Linux has no prebuilt package (only source) — Windows 11.0rc0 from the MinGW track is a Windows binary
  and cannot run inside a Linux VM. To put 11.0rc0 into QEMU one would need a source build on Linux (hours).
- No KVM/WHPX: QEMU runs in TCG software emulation mode (`-accel tcg,thread=multi`). It works on any x86_64 Windows.
- Guest memory 2 GB is enough for Sage startup + small computations; launcher allows `SAGE_QEMU_MEM=4096`.
- `vm/` also contains the SSH private key `id_sage` used during build (authorized in the guest) — harmless for a local VM.
