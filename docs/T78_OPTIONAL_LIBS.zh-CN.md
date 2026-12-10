# T78 —— 缺失可选库再筛查（33 项 absent）

任务：**T78 [P1] 对 P2 能力矩阵（`CAPABILITY_MATRIX.md`，2026-12-06 快照）中 33 项 absent
feature 重新逐项筛查**，并在本机原生 Windows 上安装/验证所有可达项（PyPI win_amd64/cp312
wheel、conda-forge win-64 包、或可移植上游源码）。

- 日期：2026-12-08
- 主机：原生 Windows x86_64，Python 3.12.13（conda 环境 `sage-dev`），MSVC 2019 BuildTools 14.29，ECL 24.5.10
- Sage：10.10（可编辑安装源码树 `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10`）
- 环境激活：`call D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat`
- pip 安装索引：`https://mirrors.aliyun.com/pypi/simple/`
- conda 可用性查询：`https://api.anaconda.org/package/conda-forge/<name>`
- GitHub/源码下载：`curl --ssl-no-revoke`
- **本任务没有重建能力矩阵**（由根代理统一执行），只做筛查并给出建议。

## 1. 汇总

| 指标 | 数量 |
|---|---|
| 筛查 feature 数 | 33 |
| **本任务新增 present** | **8** |
| 仍然 absent（不可移植/未尝试） | 25 |
| 建议重建能力矩阵 | 是（8 项将翻为 present） |

本任务新增 present：
`benzene`, `buckygen`, `kenzo`, `mathics`, `plantri`, `rpy2`, `rubiks`, `sloane_database`。

仍然 absent：`32_bit`, `brial`, `cplex`, `csdp`, `flatter`, `fricas`, `gap_package_atlasrep`, `gap_package_hap`, `giac`, `gurobi`, `jupymake`, `khoca`, `macaulay2`, `magma`, `maple`, `mathematica`, `matlab`, `octave`, `ptyprocess`, `rankwidth`, `regina`, `sage.libs.giac`, `sage.libs.linbox`, `sage_numerical_backends_coin`, `scilab`。

## 2. 逐项筛查表

说明："win-64 可用性" = 官方 Windows 制品（PyPI wheel / conda-forge win-64 / 上游源码）；
"本次动作" = 实际做了什么；"验证结果" = 本机最终 Sage feature 探针结果。

| # | Feature | 来源 / win-64 可用性 | 本次动作 | 验证结果 | 结论 |
|---|---|---|---|---|---|
| 1 | 32_bit | 不适用——探针为 `sys.maxsize <= 2**32`（sage/features/bitness.py） | 无 | win64 上按定义返回 False | **按定义 absent**，无法也不应设为 present；不算缺口 |
| 2 | benzene | 上游 `benzene-20130630.tar.bz2`（Sage 镜像）；纯 C | **用 MSVC 2019 编译**（POSIX 头 shim）；benzene.exe 装入 env Scripts | FEATURE benzene True；`benzene 2 p` 输出 planar_code 数据 | **已 present** |
| 3 | brial | conda-forge brial 无 win-64；feature 为 BuildModule（`sage.rings.polynomial.pbori.pbori`） | 无 | 构建时被禁用（`brial_enabled` 为 False），模块未构建 | absent——需带 libbrial 重建 sagelib（超出范围） |
| 4 | buckygen | 上游 `buckygen-1.1.zip`（Sage 镜像）；纯 C | **用 MSVC 2019 编译**：先修复 29 处 C99 VLA 为定长数组 + POSIX shim；buckygen.exe 装入 env | FEATURE buckygen True；`buckygen -d 22d` 输出 "Number of fullerenes generated with 13 vertices: 0" | **已 present** |
| 5 | cplex | PyPI `cplex` 22.2.0.1 有 cp312-win_amd64 wheel（32.7 MB，IBM 求解器库） | 未安装：Sage feature 需要独立 Cython SPKG `sage_numerical_backends_cplex`，当前 sagelib 无 cplex 后端模块 | FEATURE cplex False | absent——库可装，但后端模块未构建 |
| 6 | csdp | 上游 github.com/dimpase/csdp（autotools，需 BLAS）；无 PyPI；conda-forge 无 win-64 | 未尝试（限时）；可行路线为 MSVC + env 内 OpenBLAS | 探针需要在 PATH 中有 `theta` | absent——**建议后续单独建库任务** |
| 7 | flatter | Sage 10.10 的 `build/pkgs` 无此 SPKG；PyPI flatter 0.0.3 是无关包；conda-forge 无 win-64 | 无 | 找不到 flatter 可执行文件 | absent——上游无 Windows 制品，不可行 |
| 8 | fricas | conda-forge 有 **win-64** 构建（fricas 1.4.0，3 个文件），但运行需 ECL + 前缀重定位；源码构建需 autotools + C 工具链 | 未尝试 | 找不到 fricas 可执行文件 | absent——理论上可通过 conda 解包可达；列为后续项 |
| 9 | gap_package_atlasrep | GAP 包；GAP 运行时受 MSYS2/Cygwin ABI 阻塞（T02/T03） | 无 | 无法探测（libgap 在原生 Python 中无法初始化） | absent——被 GAP 移植阻塞（矩阵已记录） |
| 10 | gap_package_hap | 同上 | 无 | 同上 | absent——被 GAP 移植阻塞 |
| 11 | giac | 官方 Windows 安装包 xcaswininst.exe（NSIS，260 MB）；conda-forge 无 win-64；无 PyPI | 开始下载，但上游服务器约 20 KB/s（2 分钟仅 2.6 MB），已中止；7-Zip 26.06 可解 NSIS | 探针需要在 PATH 中有 giac | absent——原理可行（NSIS 解包 + PATH），本机受下载带宽限制 |
| 12 | gurobi | PyPI `gurobipy` 14.0.0 有 cp312-win_amd64 wheel（10.4 MB） | 未安装：feature 需要独立 Cython SPKG `sage_numerical_backends_gurobi`（当前 sagelib 无后端） | FEATURE gurobi False | absent——同 cplex |
| 13 | jupymake | PyPI JuPyMake 0.9 仅 sdist；依赖 polymake（原生 Windows 无 polymake） | 无 | JuPyMake 无法 import | absent——无 polymake 不可行 |
| 14 | kenzo | 上游 `kenzo-1.1.10.tar.gz`（GitHub）+ 本机 ECL 24.5.10 | **用 ECL/ASDF 构建 Kenzo 单体 fasl**（`kenzo.fasc`，1,048,185 字节），装入 D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\kenzo；在 env_sage_dev.bat 设置 KENZO_FAS | FEATURE kenzo True；独立 ECL 中 `(cat:sphere 2)` -> [K1 Simplicial-Set]；内嵌 ECL require 成功 | **已 present** |
| 15 | khoca | PyPI 仅 sdist 1.5（28 个 wheel 均非 win_amd64）；setup.py 的 Windows 分支硬编码 `C:\msys64` 的 GMP/PARI 路径；C++ 扩展 | 已通过 aliyun 尝试 `pip install khoca`；wheel 构建超过 8 分钟未完成（已终止） | import khoca 不可用 | absent——无 Windows wheel、无 msys64 工具链，C++/PARI 构建在本机不可行 |
| 16 | macaulay2 | 无原生 Windows 版 | 无 | sage.interfaces.macaulay2 不可用 | absent——不可行 |
| 17 | magma | 商业软件（需授权） | 无 | 接口不可用 | absent——不可行 |
| 18 | maple | 商业软件（需授权） | 无 | 接口不可用 | absent——不可行 |
| 19 | mathematica | 商业软件（需授权） | 无 | 接口不可用 | absent——不可行 |
| 20 | mathics | PyPI Mathics3 10.0.1 py3-none-any（+ 纯 Python 依赖） | **pip 安装**（aliyun 镜像）：Mathics3、Mathics3_Scanner、pint、Pympler、palettable、Timed-Threads、flexcache、flexparser、tzlocal、chardet | FEATURE mathics True（import mathics 成功） | **已 present**（仅 import 级探针；见局限） |
| 21 | matlab | 商业软件（需授权） | 无 | 接口不可用 | absent——不可行 |
| 22 | octave | conda-forge octave 无 win-64；官方 Windows 安装器存在；Sage 接口基于交互式 pexpect | 无 | octave 不在 PATH | absent——未尝试（安装重、接口风险） |
| 23 | plantri | 上游 `plantri58.tar.gz`（ANU）；单文件 C | **用 MSVC 2019 编译**；plantri.exe 装入 env | FEATURE plantri True；`plantri 4` -> "1 triangulations written" | **已 present** |
| 24 | ptyprocess | PyPI 0.7.0 纯 wheel，且 env 中已预装 | 测试 import | import ptyprocess 失败：ModuleNotFoundError: No module named 'fcntl' | absent——ptyprocess 仅支持 POSIX；Windows 端改用 pywinpty/ConPTY |
| 25 | rankwidth | Sage SPKG `rw`；conda-forge rw 无 win-64；feature 为 BuildModule（`sage.graphs.graph_decompositions.rankwidth`） | 无 | 模块未构建（`rankwidth_enabled` 为 False） | absent——需带 librw 重建 sagelib（超出范围） |
| 26 | regina | PyPI regina 7.4.1：**所有版本均无 cp312（或 abi3）win_amd64 wheel**，且无 sdist；conda-forge 无 regina | 无 | import regina 失败 | absent——无 Windows wheel；源码构建 Regina C++ 是大型工程 |
| 27 | rpy2 | PyPI 元包 3.6.9（纯）+ rpy2-rinterface 3.6.7 cp312-win_amd64 wheel + rpy2-robjects 纯 wheel | **pip 安装**（aliyun 镜像） | FEATURE rpy2 True（import rpy2 成功） | **已 present**（仅 import 级；真正使用需安装 R） |
| 28 | rubiks | 上游 `rubiks-20070912-unix.tar.bz2`（Sage package release）；C/C++ 混合 | **用 MSVC 2019 构建全部 6 个二进制**（optimal 需 sigsetjmp shim）；安装 cu2、size222、optimal、mcube、dikcube、cubex | FEATURE rubiks True（6 个二进制的 JoinFeature） | **已 present** |
| 29 | sage.libs.giac | giac + 编译版 `sage.libs.giac` 模块（libgiac C++ 绑定）的 JoinFeature | 无 | 编译模块未构建 | absent——需 libgiac + 重建 sagelib；仅解包 CLI 不能启用 |
| 30 | sage.libs.linbox | 编译版 LinBox 模块；按 LINBOX_PORT_ASSESSMENT.md 受阻 | 无 | 模块未构建 | absent——受 LinBox/Givaro/FFLAS-FFPACK 移植阻塞 |
| 31 | sage_numerical_backends_coin | PyPI 仅 sdist（Cython）；需 Cbc；conda-forge `coin-or-cbc` **有** win-64 构建 | 无 | 后端未构建；MixedIntegerLinearProgram(solver='coin') 失败 | absent——后端 SPKG 需在 Windows 上以 Cython 针对 sagelib 构建 |
| 32 | scilab | 官方 Windows 安装器存在；conda-forge scilab 无 win-64；Sage 接口基于 pexpect | 无 | scilab 不在 PATH | absent——未尝试 |
| 33 | sloane_database | OEIS stripped.gz（34.0 MB）+ names.gz（7.9 MB，来自 oeis.org）；安装为 sloane-oeis.bz2 / sloane-names.bz2 | **下载并用 SloaneEncyclopedia.install_from_gz 安装**到 %USERPROFILE%\.sage\db\sloane | FEATURE sloane_database True；SloaneEncyclopedia[60843] -> [1, 6, 21, 107, 47176870]；sequence_name(1) -> Number of groups of order n. | **已 present** |

## 3. 环境改动 / 安装内容

### 3.1 加入 `sage-dev` 的二进制（经 Scripts 进入 PATH）

| 二进制 | 来源 | 大小（字节） |
|---|---|---|
| plantri.exe | plantri 5.8（cl /std:c17 /O2 plantri.c） | 353,280 |
| buckygen.exe | buckygen 1.1（已修 VLA 的 buckygen.c） | 307,200 |
| benzene.exe | benzene 20130630 | 167,936 |
| cu2.exe, mcube.exe, cubex.exe | rubiks 20070912（C++ 部分） | 193,024 / 227,328 / 218,112 |
| optimal.exe, dikcube.exe, size222.exe | rubiks 20070912（C 部分） | 208,896 / 151,552 / 127,488 |

MSVC 来自 env_sage_dev.bat（VC 2019 BuildTools）。三个 shim 头文件
（`sys/times.h`、`unistd.h`、`jmp_shim.h`，目录 D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\t78src\shim）
提供这些老式 C 程序用到的 POSIX API（`times()`、`sysconf(_SC_CLK_TCK)`、`sigsetjmp`/`siglongjmp`）；
源码本身只对 C99 VLA（buckygen）做了必要小改，其余为上游原样代码。

### 3.2 Kenzo（ECL / Common Lisp）

- ECL 运行时已存在：D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\ecl\ecl.exe（ECL 24.5.10）；env 中有 ecl.dll。
- Kenzo 1.1.10 源码经 ASDF 编译：`asdf:load-system :kenzo` 成功。
- 为满足 Sage 探针（在内嵌 ECL 中调用 `(require :kenzo ...)`）生成单体 fasl：
  asdf:concatenate-source-op -> 修补 *CMBN-CONTROL* 使其在编译期有绑定 -> compile-file 得到
  D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\kenzo\kenzo.fasc（1,048,185 字节）。
- env_sage_dev.bat 增加一行（已标注 `[T78 libs-scout]`）：
  `set "KENZO_FAS=D:/sn/winports/kenzo/kenzo.fasc"`
  （使用正斜杠，避免 Common Lisp 字符串转义问题）。

### 3.3 pip 包（aliyun 镜像；未升级任何既有包）

rpy2 3.6.9、rpy2-rinterface 3.6.7、rpy2-robjects 3.6.6、
Mathics3 10.0.1、Mathics3_Scanner 10.0.1、
pint 0.26.2、flexcache 0.3、flexparser 0.4、palettable 3.3.3、Pympler 1.1、
Timed-Threads 2.0.0、tzlocal 5.4.5、chardet 7.7.0。

### 3.4 Sloane / OEIS 数据

D:\Users\liyi\.sage\db\sloane\sloane-oeis.bz2（29,426,968 B）与
sloane-names.bz2（5,779,546 B），由
sage.databases.sloane.SloaneEncyclopedia.install_from_gz 安装。

## 4. 其余 absent 项归类

- **商业软件（仅授权）**：magma、maple、mathematica、matlab——不可安装。
- **64 位/ POSIX 固有**：32_bit（x86_64 上按定义为 False）、ptyprocess（仅 POSIX；Windows 用 pywinpty）。
- **需重建 sagelib / 独立编译 SPKG**：brial、rankwidth、sage.libs.linbox、sage.libs.giac、sage_numerical_backends_coin、cplex、gurobi。cplex/gurobipy 的库级 wheel 存在，但 Cython 后端模块不在当前 sagelib 构建中。
- **GAP ABI 阻塞（既有）**：gap_package_atlasrep、gap_package_hap。
- **无可用 Windows 制品**：flatter（无 SPKG/上游 win 构建）、jupymake（需 polymake）、regina（无 cp312 win wheel、无 sdist）、khoca（无 win wheel，C++ 扩展需 msys64 GMP/PARI）、macaulay2（无原生 Windows 版）。
- **较重但理论上可达（建议后续）**：csdp（MSVC + OpenBLAS）、fricas（conda-forge win-64 解包）、giac（NSIS 解包；本机受上游下载速度阻塞）、octave/scilab（官方安装器较重；交互接口有风险）。

## 4b. 最终复测（确认证据）

所有安装完成后，在已激活环境中运行 `T78_verify.py`（172 秒），重新实例化
`sage.features.*` 中的 feature 类并打印 33 个名字的 `is_present()` 与原因（见
`T78_verify.json`）：

- **True（8 项）**：benzene、buckygen、kenzo、mathics、plantri、rpy2、rubiks、sloane_database。
- **False（25 项）**：其余全部，代表性原因：csdp/flatter/fricas/giac
  "Executable ... not found on PATH"；jupymake/khoca/regina "ModuleNotFoundError"；
  ptyprocess "No module named 'fcntl'"；sage.libs.giac "No module named 'sagemath_giac'"；
  sage.libs.linbox "No module named 'sage.rings.finite_rings.element_givaro'"；
  商业接口与 octave/scilab 为 "Interface ... is not functional: [WinError 2]"。
- 复测未包含 GAP feature（本原生构建中 libgap 初始化会挂起）；两个 gap_package_* 条目沿用
  现有矩阵中的原因。

## 5. 局限 / 注意事项

- rpy2：Sage 探针为 PythonModule('rpy2')（仅 import），现可通过；但 rpy2.robjects 仍需安装 R
  （本机找不到 R_HOME）。
- mathics：探针为 PythonModule('mathics')（仅 import），现可通过；但 Sage 接口（MathicsSession）
  在本环境失败：env 自带的 mpmath 1.4.1 与 Mathics3 10.0.1 不兼容
  （AttributeError: module 'mpmath.ctx_mp_python' has no attribute 'mpf'）。降级 mpmath 会危及
  Sage 自身符号计算，故未处理。
- kenzo：依赖 env_sage_dev.bat 中新增的 KENZO_FAS；未激活该脚本的进程看不到。
- 能力矩阵本身**未重建**；请根代理重新运行 build_capability.py + format_capability.py 确认 8 项翻转。

## 6. 证据文件

| 文件 | 内容 |
|---|---|
| T78_screen.py / T78_screen.json | 所有候选名的 PyPI + conda-forge 可用性筛查 |
| T78_wheels.py | 按 release 的 wheel 标签筛查（regina、khoca、rpy2、mathics3、pystemmer） |
| T78_verify.py / T78_verify.json | 本机对 33 项 feature 的最终复测 |
| T78_logs/pip_dryrun.txt、T78_logs/pip_install_rpy2_mathics.txt | pip 解析/安装日志 |
| T78_logs/sloane_install.log | OEIS 数据安装 + 查询验证 |
| T78_logs/compile3b.bat 等 | plantri/buckygen/benzene 的 MSVC 构建脚本 |
| T78_logs/compile_rubiks.bat、T78_logs/compile_opt2.bat | rubiks 六个二进制的 MSVC 构建脚本 |
| D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\t78src（目录） | 下载的上游源码（plantri、buckygen、benzene、rubiks、kenzo、OEIS gz） |
| D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\t78src\shim（目录） | MSVC 构建使用的 POSIX 兼容 shim |
| D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\kenzo\kenzo.fasc | 供内嵌 ECL 使用的 Kenzo 单体 fasl |
