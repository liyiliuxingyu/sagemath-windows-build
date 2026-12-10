# SageMath 10.10 - 原生 Windows（MSVC）移植版

状态：**可用的原生 Windows 移植**，基于 meson-python + MSVC（clang-cl/cl）构建，
运行于 4GB Windows 机器，不依赖 WSL/Cygwin/MSYS2。

## 快速开始

```bat
call D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat
set PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python port.py doctor
python port.py verify --quick
python check_final.py
```

预期：doctor 全 OK；verify 输出 `Sage 10.10` 且 libhomfly/coxeter3 为 True；
check_final 30/31 通过（唯一失败是外部可选 `maxima` 可执行文件缺失；`maxima_lib` 正常）。

## 文档（双语）

所有说明文档/使用文档都提供**英文原版 + 中文翻译**。入口：
[BILINGUAL_INDEX.md](BILINGUAL_INDEX.md)。

| English | 中文 |
|---|---|
| [README.md](README.md) | [README.zh-CN.md](README.zh-CN.md) |
| [USAGE.md](USAGE.md) | [USAGE.zh-CN.md](USAGE.zh-CN.md) |
| [ENVIRONMENT.md](ENVIRONMENT.md) | [ENVIRONMENT.zh-CN.md](ENVIRONMENT.zh-CN.md) |
| [LIMITATIONS.md](LIMITATIONS.md) | [LIMITATIONS.zh-CN.md](LIMITATIONS.zh-CN.md) |
| [PORT_BUILD.md](PORT_BUILD.md) | [PORT_BUILD.zh-CN.md](PORT_BUILD.zh-CN.md) |
| [BATCH_STRATEGY.en.md](BATCH_STRATEGY.en.md) | [BATCH_STRATEGY.md](BATCH_STRATEGY.md) |
| [HANDOFF.en.md](HANDOFF.en.md) | [HANDOFF.md](HANDOFF.md) |

长期工程记录：STATUS.md（中文，§1-105）；测试报告：
[T18_REGRESSION_auto.md](T18_REGRESSION_auto.md)。

## 已可用功能（概要）

- 核心代数：整数/有理数/mpfr/复数、多项式（QQ、GF、ZZ）、p-adic、数域、矩阵、线性代数。
- Singular（Groebner 基、准素分解、radical、理想运算），libSingular 使用 NTL 一致归档重建。
- PARI/GP（GP pexpect/ConPTY 接口 + libpari）。
- GAP 4.16.1（libgap.dll + gap.exe），支持 `Exec`、包、置换群；纯 GAP 包可 `LoadPackage`。
- Maxima/ECL 的 `maxima_lib`（符号微积分）、sympy、flint、ntl、m4ri。
- 可选/原生库：4ti2、nauty、igraph、pycosat、primecountpy、cddlib、meataxe、eclib、
  fplll/fpylll、Normaliz/pyNormaliz、threejs、tachyon、SAT 求解器、lrs、PALP、gfan、
  latte、msolve、tdlib、PPL/pplpy、lrcalc、cvxopt、lrslib。
- 数据库：Cremona（完整）、Jones、KnotInfo、Matroids、多面体、4d 反射多面体（数据外置）。
- 文档：完整 HTML、离线 MathJax、PDF 手册（英语/德语/法语等；已验带图 PDF）。
- CLI/工具：`sage -t`、`sage --docbuild`、`port.py`、doctest 基线驱动、能力矩阵生成器。

## 已知限制（摘要；详见 LIMITATIONS.md）

- 本 port 的 factory 多元 QQ 因式分解是非确定性的（用 `factor()` 与 Singular 接口的有界重试缓解）。
- GAP 动态模块不支持（atlasrep、hap 等需编译模块的包不可用）。
- linbox/givaro/fflas 未移植，7 个 Cython 模块与部分 features 缺失。
- 日语/中文文档 PDF 需要 pLaTeX2e/CJK 引擎，本机 MiKTeX 24.4 不提供。
- 外部商业/程序（magma/maple/mathematica/matlab 等）按设计不移植。
- `interfaces_maxima` 需要外部 `maxima` 可执行文件；本机仅 `maxima_lib` 可用。

## 项目布局（关键路径）

- Sage 源码：`D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10`（meson 构建目录 `build/cp312`）
- Port 工作区：`D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port`（脚本、文档、补丁、日志）
- 原生库：`D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports`（gap-msvc、pari-gcc、tex-alt 等）
- conda 环境：`D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev`
- 外置数据：`D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\sage-data`（4d 多面体，经 POLYTOPE_DATA_DIR 指向）

## 关键本地补丁（勿丢失）

- `patch_editable_loader.py`：缓存 meson install plan；否则 `import sage.all` 约 250s 而非 ~7s。
  **重装/重新配置 editable hook 后必须重跑。**
- `multi_polynomial_libsingular.pyx` 与 `sage/interfaces/singular.py` 中的因式分解重试。
- libSingular 必须用 NTL 一致归档链接：`libpolys_rebuild\libpolys_new.lib` + `kernel_rebuild\libkernel_new.lib`；
  并使用完整 MSVC link.exe 路径。
- 不要恢复 `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\runtime\bin\link.exe`（Cygwin 工具会遮蔽 MSVC linker）。
- doctest runner 必须使用文件重定向，不能用 subprocess PIPE。
- MiKTeX 本地补丁：polyglossia 的 `\g__xpg_unibidi_str`、french.ldf 的 `\IfDocumentMetadataT` 回退；已安装 `hyph-utf8`。

## 验证命令

```bat
cmd /c D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\run_verify.bat
python D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\check_final.py
python -u D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\run_doctest_baseline.py --include src/sage/misc --timeout 900
sage -t --serial src/sage/interfaces/gap.py
```

## 继续工作须知

1. 必须用 `env_sage_dev.bat` 激活；GAP 相关测试需把 `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc` 加入 PATH。
2. 重型 Sage 任务串行运行（共享 `~/.sage/cache` 可能竞争）。
3. 任何新增文档都要同时提供英文原文与中文翻译，并登记到 BILINGUAL_INDEX.md。
4. 完成任务后更新 STATUS.md/HANDOFF.md。


## 预期失败 / expected 列表

部分 doctest 与验证检查在本原生 Windows 移植上预期会失败：它们依赖 POSIX 特性
（权限位、/tmp、ls/cc/gfortran）、可选外部工具，或上游本身存在的格式/排序差异。
这些不会静默忽略，而是规范化记录：

- doctest_baseline_expected.json 记录预期失败的 doctest 文件及原因；基线驱动
  将其状态标记为 expected（不计为 fail），并在 T18_REGRESSION_auto.md 中逐条
  写明原因。
- check_final.py 内置 expected 列表（当前为 interfaces_maxima：缺外部 maxima
  可执行文件）；这类检查输出 OK 与 expected=1，不导致 harness 失败。结果：
  31/31 检查通过，其中 1 项为 expected。

当某项预期失败被真正修复后，应从 expected 列表删除对应条目，以锁定改进。

