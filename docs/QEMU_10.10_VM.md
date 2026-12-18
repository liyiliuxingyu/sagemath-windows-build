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


---

# SageMath 10.10 — QEMU 便携虚拟机版（Windows 宿主机）

这是一个 **免安装、解压即用** 的 SageMath Linux 虚拟机：解压后双击 `run-sage-qemu.bat`，
QEMU 启动 Ubuntu 24.04.5 LTS 并自动登录、自动进入 `sage:` 提示符。

## 文件清单

| 文件 | 说明 |
|---|---|
| `run-sage-qemu.bat` | 一键启动脚本（双击） |
| `win64-qemu\` | QEMU for Windows 便携程序（qemu-system-x86_64.exe + BIOS/firmware） |
| `sage-10.10.qcow2` | 虚拟机磁盘镜像（Ubuntu 24.04.5 + conda-forge SageMath 10.10，已压缩 qcow2） |
| `README.md` | 本说明 |

## 使用方法

1. 把本目录（含 `win64-qemu\` 和 `sage-10.10.qcow2`）**全部解压**到同一目录；
2. 双击 `run-sage-qemu.bat`；
3. 等待约 1–3 分钟（纯软件 TCG 模拟，无需 KVM/虚拟化权限）；
   屏幕会滚动内核日志，最后出现：
   ```
   SageMath 10.10 (conda-forge) - type exit to leave Sage, then 'sudo poweroff' to stop the VM.
   ┆ SageMath version 10.10 ... ┆
   sage: 
   ```
4. 直接用 Sage（`factor(123456)`、`SymmetricGroup(4).order()` ...）；
5. 退出：输入 `exit` 回到 Ubuntu shell，再输入 `sudo poweroff` 关机；或直接关掉窗口。

## 系统要求

- 64 位 Windows 10/11，**无需管理员权限、无需安装任何东西、无需联网**；
- 内存：默认给虚拟机 2 GB。若宿主机 ≥8 GB，建议：`set SAGE_QEMU_MEM=4096` 后再运行（或改 bat 文件第一处 `2048`）；
- 磁盘：运行需要约 12 GB 可用空间（qcow2 运行时会增长）；
- CPU：任何 x86_64 CPU 均可（QEMU TCG 纯软件模拟，启动较慢，之后可用）。

## 镜像里有什么

- 系统：Ubuntu 24.04.5 LTS（cloud image，内核 6.8），用户 `ubuntu`（自动登录，`sudo` 免密码）
- SageMath **10.10**（conda-forge `linux-64` 预编译包），装在 `/home/ubuntu/sage`，
  Python 3.14.11，GAP 4.15.1、Maxima、PARI/GP、Singular、FLINT、fpylll、gfan 等 standard 包；
- 登入串口控制台（ttyS0）后自动执行 `sage`；退出后是普通 bash，可 `sudo poweroff` 关机；
  `sage` 也在 PATH 里（`~/.bashrc` 已加 `/home/ubuntu/sage/bin`）。

## 版本说明（重要）

- 本 QEMU 镜像里的 Sage 是 **10.10**：这是 conda-forge 在 Linux x86_64 上最新的**预编译** Sage 版本
  （2026-12 时 conda-forge 只有 10.10，没有 11.0rc0 的 Linux 二进制包）。
- Windows 线上的最新 **11.0rc0**（MinGW 版）是 Windows 可执行产物（`mingw_x86_64_ucrt_gnu`），
  不能直接放进 Linux QEMU 运行；Linux 版 11.0rc0 只能从 GitHub 源码编译（数小时）。
- 也就是说三个版本线互相独立：`msvc/` = 10.10 MSVC Windows；`mingw/` = 11.0rc0 MinGW Windows；
  `qemu/` = 10.10 Linux（conda-forge）QEMU 镜像。

## 手动高级用法（可选）

- 更多内存：`set SAGE_QEMU_MEM=4096` 后运行 `run-sage-qemu.bat`；
- 更多 CPU 核：`set SAGE_QEMU_SMP=4`；
- SSH：可自行在命令行加 `-netdev user,id=n0,hostfwd=tcp:127.0.0.1:2222-:22 -device virtio-net-pci,netdev=n0`，
  用 ssh 登录 `ubuntu@127.0.0.1 -p 2222`（镜像里 /home/ubuntu/.ssh/authorized_keys 已含构建用公钥，见 qemu/vm/id_sage.pub）。
- 镜像关机加速：在 Ubuntu shell 里 `sudo poweroff`。

## 构建方法

见 `../README.md`（qemu 目录）：记录了 Ubuntu cloud image、cloud-init seed、micromamba 安装 conda-forge Sage、
自动登录配置、qcow2 压缩、7z 分卷上传的完整步骤与脚本。
