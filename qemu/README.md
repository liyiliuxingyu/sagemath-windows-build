# qemu/ — SageMath 11.0rc0 QEMU portable VM (Windows host) — build notes

Status: **built & verified** (2026-12-18).

The VM runs the **GitHub Release SageMath 11.0rc0 MinGW build (full content, 4.37 GB)** inside Ubuntu 24.04.5 LTS via **Wine 9.0**.
A Windows-host launcher (`run-sage-qemu.bat`, QEMU TCG) boots the VM, auto-login → `~/run-sage11.sh` → `wine64 cmd /c sage.bat` → `sage:` prompt.

## Layout

- `downloads/` — upstream inputs (ubuntu-24.04-cloudimg.img, qemu-w64-setup.exe)
- `vm/` — working VM disk `sage.qcow2`, cloud-init seed (`cidata.iso`, `user-data`, `meta-data`), SSH key, `start_vm.ps1`, `vmrun.py`, serial logs
- `dist/` — final deliverables: `SageMath-11.0rc0-QEMU.7z.00x` (split 7z), `SageMath-11.0rc0-QEMU/` staging (= extracted tree: win64-qemu, sage-11.0rc0.qcow2, run-sage-qemu.bat, README.md), SHA256SUMS.txt
- `dist/SageMath-11.0rc0-QEMU/win64-qemu/` — QEMU for Windows portable (moved from qemu/win64-qemu after staging)

## Build summary

1. Ubuntu 24.04.5 cloud image (qcow2) → `vm/sage.qcow2` (resized 20 GB), cloud-init NoCloud seed (user ubuntu, SSH key, sudo), TCG boot (`-accel tcg,thread=multi -smp 4 -m 2048`, boot ~100–170 s).
2. First pass: installed conda-forge Sage 10.10 (micromamba) — verified; later removed (the release is now 11.0rc0).
3. 4 GB swapfile, `apt-get install -y wine64 p7zip-full` (Wine 9.0, ~1.2 GB). Use `/usr/lib/wine/wine64` directly (the `/usr/bin/wine` wrapper asks for wine32).
4. **Base CPython for the portable venv**: `SageMath-11.0.rc0-win64` from the release is a venv whose `pyvenv.cfg` points to the build machine path
   (`D:/Users/.../msys64/ucrt64/bin`). Copied the stdlib+exe from the build machine's `msys64/ucrt64` (lib/python3.14 without site-packages/test, bin python*.exe + libpython DLLs, all 255 ucrt64 DLLs)
   into `~/ucrt64` in the VM, then changed `pyvenv.cfg` to `home = Z:\home\ubuntu\ucrt64\bin`, `executable = Z:\home\ubuntu\ucrt64\bin\python.exe`.
   (payload archives were served to the VM from host via `python -m http.server 8000` → guest `http://10.0.2.2:8000/`).
5. Downloaded `SageMath-11.0rc0-win64-portable.7z` (1,258,558,451 B) from the GitHub release via local HTTP → `7z x` → `~/SageMath-11.0.rc0-win64` (4.37 GB, 105,811 files).
6. **`-cpu max` is required**: with the default QEMU TCG CPU (qemu64; no AVX2) FLINT crashes with illegal instruction
   (`libflint-24 +0x429420` from `polynomial_rational_flint.cp314`). With `-cpu max` (exposes sse4/avx/avx2) `from sage.all import *` works.
7. Wine stdio quirk: with stdout redirected to a **file**, CPython dies with `init_sys_streams: OSError [WinError 6] Invalid handle`;
   piping the output (`... | tee log`) or using a tty/serial console works. Verified on the ttyS0 serial console.
8. Autostart: `~/run-sage11.sh` = `WINEDEBUG=-all; cd ~/SageMath-11.0.rc0-win64; exec /usr/lib/wine/wine64 cmd /c sage.bat "$@"`;
   added to `~/.profile` / `~/.bash_profile` for `/dev/ttyS0|/dev/tty1`; `serial-getty@ttyS0` uses `--autologin ubuntu` drop-in.
9. Verified over serial (TCP serial for automation): `sage.bat --version` → `11.0.rc0`; `factor(123456)` → `2^6 * 3 * 643`; `SymmetricGroup(4).order()` → 24; `scipy 1.17.1`; `exit` → bash prompt; `sudo poweroff` → power down.
10. Boot test: after poweroff, compressed image booted to the Wine Sage prompt again. Compressed: `qemu-img convert -c -O qcow2 -o compression_type=zstd vm/sage.qcow2 dist/sage-11.0rc0.qcow2` → 5,847,187,456 B.
11. Packaged: `SageMath-11.0rc0-QEMU/` → `7za a -t7z -mx=3 -mmt=4 -v1900m SageMath-11.0rc0-QEMU.7z SageMath-11.0rc0-QEMU` → 4 volumes → release `sagemath-11.0rc0-qemu-2026-12-18`.

## Notes

- The old 10.10 conda-forge QEMU release (`sagemath-10.10-qemu-2026-12-18`) was superseded and deleted.
- QEMU CLI used in launcher: `qemu-system-x86_64 -cpu max -accel tcg,thread=multi -smp 4 -m 2048 -drive if=virtio,format=qcow2,file=sage-11.0rc0.qcow2 -nic user,model=virtio-net-pci -display none -serial stdio -monitor none -L win64-qemu\share -name sage-qemu`
- Under Wine, numpy prints a harmless `CRASHES ARE TO BE EXPECTED - PLEASE REPORT THEM TO NUMPY DEVELOPERS` warning; computations are fine.
- This is Wine compatibility, not a native Windows VM. The native Windows experience remains the 11.0rc0 MinGW wheels / portable / setup from `mingw/`.
