# SageMath 11.0.rc0 MinGW-w64 构建计划与门禁记录

> 说明：本文件在构建后期补建；原始 `docs/MINGW64_FULL_SAGE_PLAN.md` 在接手时不存在。以下为实际执行的分阶段计划、门禁与结果，详细日志见 `mingw/ROUND258_STATUS.md` 与 `mingw/dist/GATE_REPORT_R284.md`。

## 目标与约束

- 基于 GitHub 最新版 SageMath 11.0.rc0 源码，在 Windows x64 上以 MinGW-w64/UCRT64 构建；
- 不捆绑 Cygwin/MSYS2 组件（PE 导入表审计）；
- 交付：单个 EXE 安装器、便携 7z、CPython 3.12/3.13/3.14/3.15 的 whl；
- 按阶段门禁推进并汇报。

## 阶段与门禁

| 阶段 | 内容 | 门禁/结果 |
|---|---|---|
| P0 工具链 | MSYS2 UCRT64 gcc 16.2、Python 3.14、meson/ninja；多版本 CPython 3.12/3.13/3.15 | ✔ |
| P1 基础库 | GMP/MPFR/MPC/PARI/FLINT/NTL/Singular/ECL/Maxima 等 MinGW 构建；ECL/Maxima 修复 | ✔ Maxima 进程内可用 |
| P2 sagelib | 561 个扩展编译；PARI 64-bit、NTL/squarefree、RIF/AA 修复 | ✔ 561/561 |
| P3 多版本 | build_ext_ver.py 重编 cp312/313/315；cypari2 等依赖 | ✔ 四个 Python 版本 |
| P4 运行时 | 精简 ECL/Maxima；bootstrap；libffi 预加载；纯净性审计 | ✔ 无 Cygwin/MSYS2 导入 |
| P5 GAP | GAP 4.16.1 集成 | ⚠ 采用原生 MSVC GAP 移植（MinGW 原生 GAP 内核仍失败）；Sage GAP 功能全部验证通过 |
| P6 交付物 | 便携 7z、单 EXE 安装器、mega wheel、cp314 wheel | ✔ 全部重建并实测 |

## 交付结果

- 便携 7z：`mingw/dist/SageMath-11.0.rc0-win64-portable.7z`（836.7 MiB，含 GAP）；
- 单 EXE 安装器：`mingw/dist/SageMath-11.0.rc0-win64-setup.exe`（837.4 MiB，EXIT=0/INSTALLED_OK）；
- mega wheel：cp312 889.3 MiB、cp313 834.9 MiB、cp315 889.4 MiB（均含 GAP，全新 CPython 独立验证）；
- cp314 wheel：74.5 MiB（配合便携版/安装器前缀，GAP 可用）；
- 校验和：`mingw/dist/SHA256SUMS.txt`。

## 与严格“纯 MinGW-w64”的偏差

- GAP 运行时为 GAP 官方原生 Windows MSVC 移植（`libgap.dll`/`gap-msvc.exe`），不引入 Cygwin/MSYS2；其余全部组件为 MinGW-w64/UCRT64 构建；
- MinGW 原生 GAP 内核实验：GASMAN（原 flags 在 `type.g:344` 失败；最小 flags 可过 `type.g`，但在 `vecmat.gd` 处全局变量丢失）、Boehm GC（`GC_set_handle_fork` 在 MinGW 挂起，修补后仍全局变量丢失）均未成功；
- 如必须“所有二进制均由 MinGW 编译”，GAP 是唯一未满足项。

## 已知限制

- GAP 包精简为 13 个纯 GAP 包；anupq/cohomolo/guava 的 Cygwin 外部 exe 已移除；
- 可选包 gfan/pplpy/fpylll 等未纳入；
- 部分 PowerShell 自动化宿主直接启动 python 时 GAP 可能 fastfail，建议 cmd/`sage.bat`。

