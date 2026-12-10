# 原生 Windows Sage 10.10 移植 - 环境与已验证状态

中文翻译版。英文原版：[ENVIRONMENT.md](ENVIRONMENT.md)。

最后更新：2026-12-07（移植收尾任务板 T58+ 第 1 轮）。本页是运行与复验的快速参考；
更详细历史在 STATUS.md。

## 激活（必须用这个，而不是普通 conda activate）

    call D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat
    set PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%   REM GAP doctest 需要

`env_sage_dev.bat` 会运行 vcvars64（MSVC INCLUDE/LIB）、设置 sage-dev 的
CONDA_PREFIX、PYTHONUTF8，并运行 activate.d（SAGE_DOC、POLYTOPE_DATA_DIR、
graphviz/MiKTeX 等 PATH 追加）。

## 验证命令

    python D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\port.py doctor
    python D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\port.py verify --quick
    python D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\check_final.py      REM 30/31 通过，约 2 分钟
    python -u D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\run_doctest_baseline.py --include src/sage/misc
    cmd /c D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\run_verify.bat       REM 以上全部

## 关键本地补丁（重建/重装时务必保留）

| 领域 | 补丁 | 重应用脚本 |
|---|---|---|
| 导入速度 | `_sagemath_editable_loader.py` 缓存 meson install plan（`_skip_rebuild_tree`）；否则 `import sage.all` 约 250s 而非 ~7s | `patch_editable_loader.py` |
| 因式分解 | `multi_polynomial_libsingular.pyx` 的 `factor()` 重试（24 次）+ `sage/interfaces/singular.py` 新增 `SingularElement.factorize()` 重试；本 port factory 因式分解非确定性 | 手工修改（见 STATUS 100） |
| libSingular DLL | 必须用 NTL 一致归档 `libpolys_rebuild\libpolys_new.lib` + `kernel_rebuild\libkernel_new.lib`；使用完整 MSVC link.exe 路径（GAP runtime 的 Cygwin `link.exe` 会遮蔽，已改名 `link.exe.bak`） | `restore_rebuilt_libs.bat` |
| GAP | `gap-msvc` 的 libgap.dll/gap.exe；iostream.c 的 Windows `FuncExecuteProcess`；files.gd 的 PATH 分号解析；libgap 导入时 eager init |（源码构建） |
| doctest | forker.py 的 Windows fd 捕获；doctest runner 必须文件重定向，不能用 subprocess.PIPE（子进程继承 PIPE 会 0xC0000409） | 手工修改 |
| GP | sagespawn.py 的 ConPTYSpawn、`_use_conpty=True`、临时路径正斜杠、`GP_DATA_DIR=D:/sn/winports/pari-data/share/pari`（galdata） | `sage/interfaces/gp.py` |
| 文档 | MiKTeX `hyph-utf8` + `initexmf --mklangs`；`french.ldf` 的 `\providecommand\IfDocumentMetadataT[1]{}` 回退；polyglossia 的 `\g__xpg_unibidi_str` 回退；PDF 构建用 `SAGE_DOCBUILD_SKIP_SOURCES=1` | `patch_french_ldf.py`、polyglossia 手工编辑 |
| GAP 包 | 纯 GAP 包可加载；动态模块不支持（构建无 dynl.c，HAVE_DLOPEN 未定义） | 见 STATUS 103 |

## conda 外安装的可选库

- `lrslib`（lrs/redund/lrsnash + liblrs.dll）从 conda-forge win-64 解包到
  `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\lrslib`，二进制复制到 `<env>\Library\bin`；feature `lrslib` = True。
- `lrcalc`（pip）、`cvxopt`（pip）——features `lrcalc_python`、`cvxopt` = True。
- GAP runtime：`D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\runtime\opt\gap-4.16.1`（174 个包）；
  `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\runtime\bin\link.exe` 必须保持改名状态。
- PARI/GP：`D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pari-gcc`（gp.exe + GCC libpari）；galdata 在
  `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pari-data\share\pari\galdata`。

## 已知限制（简表）

- factory 的 QQ 多元因式分解非确定性（用重试缓解）；
- GAP 动态模块/编译型 GAP 包不支持；
- 日语/中文文档 PDF 需要 pLaTeX/CJK 引擎，本机 MiKTeX 不提供；
- 外部程序（magma/maple/mathematica/maxima 二进制等）按设计不提供；
- linbox/givaro/fflas 无 win-64 conda 构建，未移植（见 STATUS 103）。


### T60 修复：factory 确定性种子 + FLINT 因式分解回退

factory 的随机数生成器默认用 time(0) 做种子，导致本 port 的 QQ 多元因式分解
不确定（且经常出错）。现在有两处本地补丁修复：

1. _factory_seed()（位于 multi_polynomial_libsingular.pyx 与
   sage/interfaces/singular.py）在每次因式分解尝试前调用 libSingular.dll 导出的
   factoryseed(int)，使用确定性种子序列（1、2、3、...）。因式分解现在完全
   确定：同一输入总是同一结果，常见输入首次尝试即成功。
2. 当 factory 仍把某个 QQ 多元多项式判为不可约时，factor() 回退到 FLINT 3.5
   的 fmpq_mpoly_factor（multi_polynomial_libsingular.pyx 中的
   _flint_factor_qq()），由 FLINT 正确分解。这也修复了 factory 存在确定性
   算法缺陷的输入（例如 (x^2+y)*(y^2+x)）。

验证：目标多项式 50/50 正确且结果唯一确定；(x^2+y)*(y^2+x)、随机乘积、
9*A*B^2 等全部正确；sage -t src/sage/interfaces/gap.py 全部通过。



### GAP 动态模块支持（T62，原生 Windows 实现）

本 port 的 GAP 4.16.1 现在实现了 Windows 动态模块加载：已修改
gap-msvc/src/modules.c，使 SyLoadModule 使用 LoadLibraryA/GetProcAddress 替代
POSIX dlopen；重链了 libgap.dll 与 gap.exe，并把新 libgap.dll 复制到所有
GAP 相关 pyd 旁（旧版保留为 .bak）。

验证：LoadDynamicModule('hello_win.dll') 可加载编译测试模块并调用其函数，
常规 GAP 功能正常。LoadPackage('atlasrep') 现在能进入模块加载步骤，但官方
GAP Windows runtime 的包模块是 Cygwin 构建的 .so，LoadLibrary 无法加载；
用 MSVC 重编 orb 包模块后加载崩溃(0xC0000005)，因此编译型 GAP 包仍需逐包
ABI 工作。

### SnapPy（T65）

pip 安装了 SnapPy 3.3.2（含 spherogram/FXrays/plink/snappy_manifolds 的
win_amd64 wheels）；import snappy 正常，snappy feature 可用。



### 日语/中文 PDF 手册（T64）

- 已安装 TinyTeX 1（Windows）到 D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\tinytex；通过 tlmgr 安装 platex、
  uplatex、jsclasses、collection-langjapanese、collection-langchinese、
  collection-xetex、gnu-freefont（FreeSerif/FreeSans/FreeMono）。
- latexmk_lite.py 已支持 pLaTeX/uLaTeX：设置 SAGE_LATEX_ENGINE=platex 或 uplatex 时
  运行引擎多遍并用 dvipdfmx 把 DVI 转成 PDF。
- sage_docbuild/builders.py 的 Windows LaTeX 前导注入已用
  \ifdefined\pdfmapfile 保护 pdfTeX 专用的 fontawesome 映射命令。
- 已成功生成：ja/tutorial（244KB，upLaTeX+dvipdfmx）、zh/tutorial（328KB，
  XeLaTeX + xeCJK + gnu-freefont 字体）。
- 中文手册需要 TeX Live 的 gnu-freefont 包（Sphinx 默认 FreeSerif/FreeSans 字体）；
  日语手册需要 upLaTeX + jsclasses。



### Singular factory GF 加法表（gftables）——构建后必需步骤

factory 的 GF(2^n) 加法表不会被 meson 构建安装；缺失时 GF(2^n) 运算会在
factory/gfops.cc 断言失败并以 0xC0000409 退出。本 port 提供：

    install_gftables.py   （python，复制 146 个表）
    install_gftables.bat  （包装脚本，先激活 env）

它把 subprojects/singular/factory/gftables 复制到
$SAGE_LOCAL/share/singular/gftables 以及 <port>/install/share/singular/gftables。
sage/libs/singular/singular.pyx 在 siInit() 后调用 libSingular.dll 导出的
set_gftable_dir()，优先使用 SAGE_LOCAL/share/singular，其次旧 install 路径。
run_verify.bat 现在会自动运行 install_gftables.bat。

### Givaro 核心 MSVC 构建（T76）

Givaro 4.2.0 核心现可用 clang-cl/MSVC 原生构建：36/36 编译单元、静态库
givaro.lib，C++ 验收测试（Integer、ZRing<Integer>、Modular<Integer>）通过。
组件、注意事项（/MT 静态 gmpxx、GMP_NO_CXX 仅十进制流输出、LLP64 待复核）与
修正后的工作量评估见 T76_GIVARO_REPORT.md（及 .zh-CN.md）：Givaro 核心约 1 小时；
生产级单库 1-3 天；FFLAS-FFPACK 3-7 天；LinBox 1-2 周。

