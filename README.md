# SageMath 10.10 - Native Windows build (MSVC / clang-cl)

[中文说明见下方](#中文说明)

This repository contains the scripts, patches, configuration and bilingual
engineering reports for building **SageMath 10.10 natively on Windows 10/11
x64** with the MSVC toolchain (MSVC 19.29 / clang-cl, MSVC ABI), without
WSL, Cygwin, MSYS2 or MinGW in the final build.

**MinGW-w64 track (2026-12-16): SageMath 11.0.0.rc0 from-scratch MinGW-w64 build is complete** — single EXE installer, portable 7z, cp312/cp313/cp314/cp315 self-contained wheels, MinGW-native GAP 4.16.1 + full GAP package set, gfan, fpylll/pplpy/cvxopt, Maxima/PARI/Singular/FLINT. See [docs/MINGW64_SAGE_11.0rc0.md](docs/MINGW64_SAGE_11.0rc0.md) and release [mingw64-sage-11.0rc0-2026-12-16](https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/mingw64-sage-11.0rc0-2026-12-16).

Status (2026-12-09, MSVC track): all porting tasks are complete (task board 94/94),
full CI PASS, and the remaining known limitations are documented in
`docs/LIMITATIONS.md`.


## GitHub Releases — classification guide (2026-12-19)

Releases are grouped into three categories (plus two archive releases):

| Category | Release | Contents | Use when |
|---|---|---|---|
| **MSVC** | [wheel-msvc-numpy255-2026-12-13](https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/wheel-msvc-numpy255-2026-12-13) | SageMath 10.10 mega wheels for CPython 3.12 / 3.13 / 3.14 / 3.15 (`win_amd64`) + primecountpy | you use official python.org CPython |
| **MinGW** | [mingw64-sage-11.0rc0-2026-12-16](https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/mingw64-sage-11.0rc0-2026-12-16) | SageMath 11.0rc0: MinGW CPython 3.12/3.13/3.14/3.15 wheels, portable 7z, setup.exe, runtime zips | you want the newest (11.0rc0) build or MinGW-w64 UCRT64 Python |
| **QEMU** | [sagemath-11.0rc0-qemu-2026-12-18](https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/sagemath-11.0rc0-qemu-2026-12-18) | QEMU portable VM (Ubuntu 24.04 + Wine runs the 11.0rc0 MinGW full build) | you want zero-install / no Python setup |
| Archive | [mingw64-sage-2026-12-11](https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/mingw64-sage-2026-12-11) | old passagemath 10.8.15 portable | historical reference |
| Archive | [backups-2026-12-09](https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/backups-2026-12-09) | project backups (split 7z) | historical reference |

`wheel-multiabi-msvc-2026-12-12` was a duplicate of the MSVC release and has been removed; the same for old pre-fix releases.

## Repository layout

| directory | contents |
|---|---|
| `msvc/` | the native MSVC/clang-cl build track: build/verification scripts, Sage source patches, winports (Givaro, GAP, FFLAS-FFPACK, LinBox) build assets |
| `vm/` | historical Note: the early project phase tried to use a Cygwin/MSYS2-style toolchain (and a VM) - the notes and Cygwin-scan scripts are kept here; the final MSVC track does not depend on them |
| `mingw/` | MinGW-w64 track: `11.0rc0/` scripts + full-optional SageMath 11.0.rc0 build/release (2026-12-16); older `README.md` context |
| `docs/` | bilingual (EN + zh-CN) project reports, status/handoff logs, limitations, usage notes, bilingual index |
| `tools/` | helper scripts (e.g. `make_sage_patches.py`) |

## MSVC build track (quick overview)

All paths below are those used on the development machine; adapt them to Your
own disk layout (the scripts are parameterised by environment variables where
practical).

1. **Host prerequisites**: Windows 10/11 x64, Visual Studio 2019 BuildTools
   (`cl`, `link`, `lib`), clang-cl (from the VS installation or conda),
   a conda environment `sage-dev` with the Sage dependencies (GMP, MPFR,
   FLINT, NTL, PARI/GP, Singular, ...), Python 3.12, meson-python.
2. **Givaro 4.2.0** (native library): `msvc/winports/givaro-msvc/` scripts
   build `givaro.lib` with clang-cl; used by `element_givaro` modules.
3. **GAP 4.16.1 runtime + native MSVC GAP kernel**: see
   `msvc/winports/` and the GAP scripts (`rebuild_gap_*.bat`,
   `gap_link_attempt3.bat`, ...). The official Windows GAP runtime is
   Cygwin/MSYS2-built; the native kernel (`libgap.dll`) is rebuilt with
   clang-cl and the official GAP library tree is used for the GAP language
   level.
4. **FFLAS-FFPACK 2.5.0 / LinBox 1.7.0** (native headers + small library):
   `msvc/scripts/fflas_linbox_msvc_setup.py` stages and patches the header
   trees; `msvc/scripts/build_linbox_native.bat` builds `liblinbox.lib` and
   the LinBox-dependent Sage modules (`matrix_modn_dense_float`,
   `matrix_modn_dense_double`, `matrix_rational_sparse`) with clang-cl, and
   `patch_install_plan_linbox.py` registers them in the editable install.
5. **Sage source tree**: apply
   `msvc/sage-patches/sagemath-10.10-native-windows.patch` to a pristine
   `sagemath-10.10/src` tree (or use the full modified files under
   `msvc/sage-patches/files/`). Configure/build with meson-python inside
   the `sage-dev` environment (see `msvc/scripts/env_sage_dev.bat` for the
   environment variables used in the project).
6. **Post-build**: install Singular gftables, register the manually built
   LinBox modules (see step 4), and run
   `msvc/scripts/run_verify.bat` and `run_ci.bat --with-check-final`.

Key reports:
- `docs/STATUS.md` - full chronological engineering log (sections 1-136).
- `docs/HANDOFF.md` - compact handoff notes.
- `docs/BILINGUAL_INDEX.md` - index of all bilingual reports.
- `docs/T92_FFLAS_LINBOX_MODULES.md` - native FFLAS/LinBox module build.
- `docs/T91_GAP_FIX.md` - GAP/libgap initialization crash fix.
- `docs/LIMITATIONS.md` - known limitations.

## Patches

`msvc/sage-patches/sagemath-10.10-native-windows.patch` is a unified diff
against the official SageMath 10.10 source tree. Apply with:

    git apply -p1 msvc/sage-patches/sagemath-10.10-native-windows.patch
    # or: patch -p1 < msvc/sage-patches/sagemath-10.10-native-windows.patch

`msvc/sage-patches/files/` additionally contains the complete modified
files, and `FILES.md` lists them.

## VM track

The early phase of the project investigated a VM/Cygwin-style build and
the reference Sage-on-Windows builds (MSYS2/Cygwin). Those attempts were
blocked by the Cygwin/MSYS2 ABI of the official GAP runtime and are
documented in `vm/notes/`; `vm/scripts/` contains the Cygwin dependency
scan helpers. The final build track is the native MSVC one.

## MinGW track (future work)

`mingw/` is a placeholder for a possible future from-scratch MinGW-w64
build. It contains a plan and notes on the differences from the MSVC
track; nothing there is built or tested yet.

## Full project backups (GitHub Releases)

The complete development trees are archived as split 7-Zip volumes in the
GitHub release **backups-2026-12-09**:
https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/backups-2026-12-09

| archive | contents |
|---|---|
| `singular-port.7z.001` | all port scripts, logs and task artefacts (~22 GiB raw) |
| `sage-10.10.7z.001` | Sage 10.10 sources + built tree (~5 GiB raw) |
| `winports.7z.*` | native dependency/build trees (GAP, Givaro, FFLAS/LinBox, TeX, caches) |
| `conda-env-sage-dev.7z.*` | the `sage-dev` conda environment (binary environment) |

Extract with:

    7z x <archive>.7z.001 -o<target-dir>

Checksums, sizes and file lists are in `docs/BACKUPS_MANIFEST.md`. The
repository itself (scripts, patches, reports) is the primary deliverable;
the archives are a complete snapshot including build outputs and caches.

## Installable wheels (pip)

Self-contained wheels for CPython 3.12, 3.13 and 3.14 on Windows x64 are
published in the GitHub release **wheel-multiabi-2026-12-10**:
https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/wheel-multiabi-2026-12-10

    py -3.13 -m venv C:\SageEnv
    C:\SageEnv\Scripts\pip install sagemath-10.10-cp313-cp313-win_amd64.whl
    C:\SageEnv\Scripts\sage -c "print(factor(2024))"

Assets: `sagemath-10.10-cp312-cp312-win_amd64.whl` (1857 MiB),
`...cp313-cp313...` (1649.9 MB), `...cp314-cp314...` (1618.6 MB). Each wheel
bundles Sage 10.10, the Python dependencies for its ABI, runtime DLLs, share
data and the full GAP 4.16.1 runtime including the optional package collection.
Full variants (Cremona database + all bundled packages) are split 7z archives
`sagemath-10.10-cp312-full.7z.001/.002`, `...cp313-full...`, `...cp314-full...`
in the same release; extract with 7-Zip and pip-install the contained wheel.
Builder/test scripts: `tools/wheel/`; details: `docs/T93_WHEEL.md` and
`docs/T94_MULTIPYTHON.md`; Python 3.7-3.15 status: `docs/WHEEL_VERSIONS.md`.

## MinGW-w64 portable SageMath (passagemath 10.8.15)

A runnable MinGW-w64 (UCRT64) build of SageMath is published in the
release **mingw64-sage-2026-12-11**:
https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/mingw64-sage-2026-12-11

It is the modular passagemath 10.8.15 distribution built with gcc 16.2.0
and Python 3.14.10 via MSYS2. Extract
`sagemath-mingw64-passagemath10.8.15.7z.001` with 7-Zip and run
`SageMath-MinGW64-10.8.15\sage.cmd --version` /
`...\sage.cmd -c "print(factor(2024))"`. The bundle is relocatable
(verified after moving and after extraction). Details and limitations:
`docs/MINGW64_SAGE.md`.
## License

MIT (see `LICENSE`). Third-party components (SageMath, GAP, Singular,
Givaro, FFLAS-FFPACK, LinBox, ...) keep their own licenses; this
repository only contains build scripts, patches and reports.

---

# 中文说明

本仓库包含在 **Windows 10/11 x64 上原生构建 SageMath 10.10**（MSVC 19.29 /
clang-cl，MSVC ABI；最终构建不依赖 WSL/Cygwin/MSYS2/MinGW）所需的脚本、补丁、
配置和双语文档。

状态（2026-12-09）：所有移植任务完成（任务板 94/94），完整 CI PASS；剩余已知
限制见 `docs/LIMITATIONS.md`。


## GitHub Releases 分类指南（2026-12-19 整理）

| 类别 | Release | 内容 | 什么时候用 |
|---|---|---|---|
| **MSVC** | [wheel-msvc-numpy255-2026-12-13](https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/wheel-msvc-numpy255-2026-12-13) | SageMath 10.10，CPython 3.12/3.13/3.14/3.15 的 `win_amd64` mega wheel（4 个 wheel + primecountpy） | 用 python.org 官方 CPython |
| **MinGW** | [mingw64-sage-11.0rc0-2026-12-16](https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/mingw64-sage-11.0rc0-2026-12-16) | SageMath 11.0rc0：MinGW CPython 3.12/3.13/3.14/3.15 wheels、portable 7z、setup.exe、runtime zip | 要最新版（11.0rc0）或 MinGW-w64 UCRT64 Python |
| **QEMU** | [sagemath-11.0rc0-qemu-2026-12-18](https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/sagemath-11.0rc0-qemu-2026-12-18) | QEMU 便携虚拟机（Ubuntu 24.04 + Wine 运行 11.0rc0 MinGW 完整版） | 不想安装/不想配 Python |
| 归档 | [mingw64-sage-2026-12-11](https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/mingw64-sage-2026-12-11) | 旧版 passagemath 10.8.15 便携包 | 历史参考 |
| 归档 | [backups-2026-12-09](https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/backups-2026-12-09) | 工程备份（7z 分卷） | 历史参考 |

`wheel-multiabi-msvc-2026-12-12` 与 MSVC release 内容重复，已合并删除；旧的修复前 release 也已删除。

## 目录结构

| 目录 | 内容 |
|---|---|
| `msvc/` | 原生 MSVC/clang-cl 构建线：构建/验证脚本、Sage 源码补丁、winports（Givaro、GAP、FFLAS-FFPACK、LinBox）构建资料 |
| `vm/` | 早期尝试过的 Cygwin/MSYS2/虚拟机路线的历史文档与 Cygwin 扫描脚本；最终构建线不依赖它们 |
| `mingw/` | 未来 MinGW-w64 从零构建的计划占位 |
| `docs/` | 双语（EN + zh-CN）工程报告、状态/交接日志、限制说明、用法说明、双语索引 |
| `tools/` | 辅助脚本（如生成 Sage 补丁的 `make_sage_patches.py`） |

## MSVC 构建线（概要）

1. **主机依赖**：Windows 10/11 x64、VS2019 BuildTools、clang-cl、conda 环境
   `sage-dev`（GMP/MPFR/FLINT/NTL/PARI/Singular 等）、Python 3.12、meson-python。
2. **Givaro 4.2.0**：`msvc/winports/givaro-msvc/` 用 clang-cl 构建 `givaro.lib`。
3. **GAP 4.16.1**：官方 Windows GAP runtime + 用 clang-cl 重建的原生
   `libgap.dll`（脚本见 `msvc/winports/` 与根级 `rebuild_gap_*.bat`、
   `gap_link_attempt3.bat` 等）。
4. **FFLAS-FFPACK 2.5.0 / LinBox 1.7.0**：`fflas_linbox_msvc_setup.py` 生成并
   打补丁头文件树；`build_linbox_native.bat` 构建 `liblinbox.lib` 及依赖 LinBox
   的三个 Sage 模块（float/double 模矩阵、稀疏有理矩阵），
   `patch_install_plan_linbox.py` 注册到 editable install。
5. **Sage 源码树**：把 `msvc/sage-patches/sagemath-10.10-native-windows.patch`
   应用到干净的 `sagemath-10.10/src`（或直接使用 `files/` 下的完整修改文件），
   在 `sage-dev` 环境中用 meson-python 构建。
6. **构建后**：安装 Singular gftables、注册手工构建的 LinBox 模块，运行
   `msvc/scripts/run_verify.bat` 与 `run_ci.bat --with-check-final`。

关键文档：`docs/STATUS.md`（完整工程日志）、`docs/HANDOFF.md`、
`docs/BILINGUAL_INDEX.md`（双语报告索引）、`docs/T92_FFLAS_LINBOX_MODULES.md`、
`docs/T91_GAP_FIX.md`、`docs/LIMITATIONS.md`。

## 补丁

`msvc/sage-patches/sagemath-10.10-native-windows.patch` 是相对官方 SageMath
10.10 源码树的统一 diff；`files/` 另含完整修改文件，`FILES.md` 列出清单。

    git apply -p1 msvc/sage-patches/sagemath-10.10-native-windows.patch

## 虚拟机路线

早期研究过虚拟机/Cygwin 风格构建；由于官方 GAP runtime 的 Cygwin/MSYS2 ABI
限制而终止，相关历史文档在 `vm/notes/`，Cygwin 依赖扫描脚本在
`vm/scripts/`。最终构建线为原生 MSVC。

## MinGW 路线（尚未开始）

`mingw/` 是未来 MinGW-w64 从零构建的计划占位，包含与 MSVC 路线的差异说明；
目前没有经过构建或验证。

## 完整工程备份（GitHub Releases）

完整开发目录以分卷 7-Zip 形式归档在 GitHub Release **backups-2026-12-09**：
https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/backups-2026-12-09

| 归档 | 内容 |
|---|---|
| `singular-port.7z.001` | 全部移植脚本、日志与任务产物（原始约 22 GiB） |
| `sage-10.10.7z.001` | Sage 10.10 源码 + 构建树（原始约 5 GiB） |
| `winports.7z.*` | 原生依赖/构建目录（GAP、Givaro、FFLAS/LinBox、TeX、缓存） |
| `conda-env-sage-dev.7z.*` | `sage-dev` conda 二进制环境 |

解压命令：`7z x <archive>.7z.001 -o<目标目录>`；校验和、大小与文件清单见
`docs/BACKUPS_MANIFEST.md`。仓库本身的脚本/补丁/报告是主要交付物，
归档是包含构建产物与缓存的完整快照。

## 可安装 wheel（pip）

面向 CPython 3.12 / 3.13 / 3.14 的自包含 Windows x64 wheel 发布在 GitHub
Release **wheel-multiabi-2026-12-10**：
https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/wheel-multiabi-2026-12-10

    py -3.13 -m venv C:\SageEnv
    C:\SageEnv\Scripts\pip install sagemath-10.10-cp313-cp313-win_amd64.whl
    C:\SageEnv\Scripts\sage -c "print(factor(2024))"

资产：`sagemath-10.10-cp312-cp312-win_amd64.whl`（1857 MiB）、
`...cp313-cp313...`（1649.9 MB）、`...cp314-cp314...`（1618.6 MB）。
每个 wheel 内置 Sage 10.10、对应 ABI 的 Python 依赖、运行时 DLL、share
数据以及完整 GAP 4.16.1 运行时（含可选包集合）。完整版（含 Cremona 数据库
与全部内置包）以分卷 7z 发布：`sagemath-10.10-cp312-full.7z.001/.002`、
`...cp313-full...`、`...cp314-full...`，用 7-Zip 解压后 pip 安装其中的 .whl。
构建/测试脚本见 `tools/wheel/`；说明见 `docs/T93_WHEEL.md`、
`docs/T94_MULTIPYTHON.md`；Python 3.7-3.15 状态见 `docs/WHEEL_VERSIONS.zh-CN.md`。

## MinGW-w64 便携版 SageMath（passagemath 10.8.15）

可运行的 MinGW-w64（UCRT64）版 SageMath 发布在 Release
**mingw64-sage-2026-12-11**：
https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/mingw64-sage-2026-12-11

它是 MSYS2 中用 gcc 16.2.0 + Python 3.14.10 构建的 passagemath 10.8.15
模块化发行版。用 7-Zip 解压 `sagemath-mingw64-passagemath10.8.15.7z.001`，
运行 `SageMath-MinGW64-10.8.15\sage.cmd --version` /
`...\sage.cmd -c "print(factor(2024))"`。该包已验证可换路径使用（移动后
及解压后均可运行）。详情与限制见 `docs/MINGW64_SAGE.md`。
## 许可证

MIT（见 `LICENSE`）；SageMath、GAP、Singular、Givaro、FFLAS-FFPACK、LinBox
等第三方组件保留各自许可证。本仓库只包含构建脚本、补丁与报告。

## QEMU portable VM (SageMath 11.0rc0 GitHub MinGW release, full content, 2026-12-18)

A no-install QEMU VM edition is published in release **sagemath-11.0rc0-qemu-2026-12-18**:

https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/sagemath-11.0rc0-qemu-2026-12-18

- 4 split 7z volumes: `SageMath-11.0rc0-QEMU.7z.001` / `.002` / `.003` / `.004`;
- extract the `.001` volume, double-click `run-sage-qemu.bat`;
- Ubuntu 24.04.5 LTS + Wine 9.0 runs the GitHub Release **SageMath 11.0rc0 MinGW full build (4.37 GB)**
  and auto-login lands on the `sage:` prompt;
- no installation, no admin rights, no network needed; boots to Sage in 3-6 min (QEMU TCG; keep `-cpu max`);
- build notes: `qemu/README.md`, user guide: `qemu/dist/README.md`, combined: `docs/QEMU_11.0rc0_VM.md`.

The previous 10.10 conda-forge QEMU release (sagemath-10.10-qemu-2026-12-18) has been superseded and deleted.

## QEMU 便携虚拟机（SageMath 11.0rc0 GitHub MinGW 完整版，2026-12-18）

免安装的 QEMU 虚拟机版已发布在 Release **sagemath-11.0rc0-qemu-2026-12-18**：

https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/sagemath-11.0rc0-qemu-2026-12-18

- 4 个分卷：`SageMath-11.0rc0-QEMU.7z.001` / `.002` / `.003` / `.004`；
- 解压 `.001` 分卷，双击 `run-sage-qemu.bat`；
- Ubuntu 24.04.5 LTS + Wine 9.0 运行 GitHub Release 的 **SageMath 11.0rc0 MinGW 完整版（4.37 GB）**，自动登录后直接进入 `sage:` 提示符；
- 无需安装、无需管理员权限、无需联网；QEMU TCG 启动约 3–6 分钟（启动参数必须保留 `-cpu max`）；
- 构建记录：`qemu/README.md`；用户说明：`qemu/dist/README.md`；合并版：`docs/QEMU_11.0rc0_VM.md`。

此前基于 conda-forge 10.10 的 QEMU release（sagemath-10.10-qemu-2026-12-18）已被取代并删除。

