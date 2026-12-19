# QEMU Linux 发行版：Arch Linux / Alpine Linux（2026-12-19 任务3）

在 Windows 宿主机上用同一套 QEMU（`qemu/dist/SageMath-11.0rc0-QEMU/win64-qemu/qemu-system-x86_64.exe`）
跑两种 Linux 云镜像，并用 cloud-init（SMBIOS NoCloud：`ds=nocloud-net;s=http://10.0.2.2:<port>/`，
宿主机用 `python -m http.server` 提供 user-data/meta-data）自动创建 `sage` 用户 + root SSH key。

## 通用

- SSH 私钥：`qemu/vm/id_sage`；调用助手：`qemu/linux-vms/ssh_run.py <port> <user> <cmd|script>`（用 `mingw/py314_nuget/tools/python.exe` 跑，带 paramiko）。
- Arch：hostfwd `127.0.0.1:2223 -> 22`，用户 `sage`（有 wheel 组，root 可直接 SSH）；启动脚本 `qemu/linux-vms/arch/start_arch.ps1`。
- Alpine：hostfwd `127.0.0.1:2224 -> 22`，root 可直接 SSH；启动脚本 `qemu/linux-vms/alpine/start_alpine.ps1`。
- cloud-init HTTP 服务端口：Arch 8008，Alpine 8009（目录即各自目录，含 user-data/meta-data/vendor-data）。

## Arch Linux —— 已验证可运行 SageMath

- 镜像：`Arch-Linux-x86_64-cloudimg.qcow2`（20261215 版，570 MB）→ `arch.qcow2`，resize +20G（22G 虚拟盘）。
- 系统：Arch Linux，kernel 7.3.8-arch1-1。
- 从 Arch 官方 extra 仓库安装：`pacman -S --noconfirm --needed sagemath` → `sagemath 10.10-3`（`/usr/bin/sage`）。
- 运行验证（SSH 内执行）：
  - `sage --version` → `10.10`
  - `sage -c "print('FACTOR', factor(123456)); print('GAPORDER', SymmetricGroup(4).order())"` → `FACTOR 2^6 * 3 * 643`，`GAPORDER 24`
- 注意：这是 Arch 官方仓库的二进制包（Arch 用 PKGBUILD 从源码构建），不是本机从 GitHub 源码现场编译的。

## Alpine Linux —— VM 可启动；无 sagemath 包；源码编译未完成

- 镜像：`alpine-3.25.0-x86_64-cloudinit-r0.qcow2`（160 MB）→ `alpine.qcow2`，resize +12G。
- 系统：Alpine Linux 3.25，kernel 7.3.7-1-virt；root SSH 正常（用 /bin/sh；Alpine 无 bash）。
- `apk search sagemath` → 无结果（v3.25 共 28,734 packages）。Alpine aports 有 Package request: sagemath（#14155），并无现成包。
- 已从 GitHub 拉源码：`git clone --depth 1 --branch 11.0.rc1 https://github.com/sagemath/sage.git /opt/sage`（167.5 MB）。
- `./configure` 不存在（Sage 11.0.rc1 用 `./bootstrap` 生成）；需要 autotools（autoconf/automake/m4）等，本机尚未开始 bootstrap/编译。
- 说明：SageMath 官方不支持 musl/Alpine，从源码编译预计需要大量补丁，未完成。
