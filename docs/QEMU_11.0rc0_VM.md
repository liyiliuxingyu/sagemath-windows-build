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


---

# SageMath 11.0rc0 — QEMU 便携虚拟机版（Windows 宿主机，免安装）

这是一个 **免安装、解压即用** 的 SageMath 虚拟机：QEMU 启动 Ubuntu 24.04.5 LTS，
自动登录后通过 **Wine 9.0** 运行 **GitHub Release 里的 SageMath 11.0rc0 MinGW 完整版**
（`SageMath-11.0.rc0-win64`，4.37 GB 全量依赖），最后自动进入 `sage:` 提示符。

## 文件清单

| 文件 | 说明 |
|---|---|
| `run-sage-qemu.bat` | 一键启动脚本（双击） |
| `win64-qemu\` | QEMU for Windows 便携程序（qemu-system-x86_64.exe + BIOS/firmware） |
| `sage-11.0rc0.qcow2` | 虚拟机磁盘镜像（Ubuntu 24.04.5 + Wine 9.0 + 11.0rc0 MinGW 完整版，zstd 压缩 qcow2） |
| `README.md` | 本说明 |

## 使用方法

1. 把本目录（含 `win64-qemu\` 和 `sage-11.0rc0.qcow2`）**全部解压**到同一目录；
2. 双击 `run-sage-qemu.bat`；
3. 等待约 **3–6 分钟**（纯软件 TCG 模拟，无需 KVM/虚拟化权限；其中 Ubuntu 启动 ~1.5 分钟，Wine 里 Sage 启动 ~2–4 分钟）；
   屏幕会滚动内核日志，最后出现：
   ```
   SageMath 11.0.rc0 (GitHub MinGW release under Wine) - type exit then sudo poweroff.
   ...
   ┆ SageMath version 11.0.rc0, Release Date: 2026-12-??  ┆
   sage: 
   ```
4. 直接用 Sage：`factor(123456)` → `2^6 * 3 * 643`，`SymmetricGroup(4).order()` → `24`；
5. 退出：输入 `exit` 回到 Ubuntu shell，再输入 `sudo poweroff` 关机；或直接关掉窗口。

## 系统要求

- 64 位 Windows 10/11，**无需管理员权限、无需安装任何东西、无需联网**；
- 内存：默认给虚拟机 2 GB。若宿主机 ≥8 GB，建议：`set SAGE_QEMU_MEM=4096` 后再运行（或改 bat 文件里的 `2048`）；
- 磁盘：运行需要约 20 GB 可用空间（qcow2 运行时会增长，原镜像约 6 GB 压缩）；
- CPU：任何 x86_64 CPU 均可（QEMU TCG 纯软件模拟；启动脚本固定使用 `-cpu max` 以提供 AVX2 指令集，
  Sage 11.0rc0 的 FLINT 库需要它——**不要删掉 bat 里的 `-cpu max`**）。

## 镜像里有什么（= GitHub Release 版 SageMath 的全部内容）

- 系统：Ubuntu 24.04.5 LTS（cloud image，内核 6.8），用户 `ubuntu`（自动登录，`sudo` 免密码）
- **SageMath 11.0rc0 MinGW 完整版**：`/home/ubuntu/SageMath-11.0.rc0-win64`
  （即 release 的 `SageMath-11.0.rc0-win64-portable.7z` 解压内容，4.37 GB，含 scipy 1.17.1、matplotlib 3.10.9、
  pillow 13.0.0、GAP 4.16.1 及全部包、Maxima/ECL、PARI、Singular、FLINT、fpylll、gfan、cvxopt ...）
- **Wine 9.0**（64 位）+ 为 venv 提供标准库的 MinGW CPython 3.14.11 基础环境（`/home/ubuntu/ucrt64`，约 330 MB）
- 登录串口控制台（ttyS0）后自动执行 `~/run-sage11.sh`（=`wine64 cmd /c sage.bat`）；退出后是 bash，可 `sudo poweroff` 关机

## 说明 / 限制

- **这是 GitHub Release 的 11.0rc0 Windows（MinGW）版** 在 Wine 里运行，内容与 Windows 原生便携版完全一致。
  Wine 是兼容层：已验证 `sage.bat --version`、`factor(123456)`、`SymmetricGroup(4).order()`、scipy 等正常工作；
  个别 Windows 专有功能（如某些外部程序调用）可能在 Wine 下表现不同，Windows 原生体验仍以 wheel / 便携版为准。
- 启动时 numpy 会打印一条 `CRASHES ARE TO BE EXPECTED - PLEASE REPORT THEM TO NUMPY DEVELOPERS` 提示，
  是 Wine 环境下的已知提示，不影响计算。
- 之前上传的 10.10 conda-forge Linux 版 QEMU 镜像已由本 11.0rc0 版取代。
- 镜像不联网也能启动（cloud-init 已配置完成）。

## 构建方法

见 `../README.md`（qemu 目录）：Ubuntu cloud image + cloud-init seed + Wine 9.0 + 基础 CPython +
GitHub 11.0rc0 便携包 + 自动登录/自动启动 + qcow2 压缩 + 7z 分卷。
