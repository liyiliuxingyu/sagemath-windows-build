# Sage 10.10 原生 Windows 移植：剩余缺口清单（2026-12-05）

> 口径：Sage 自带 feature 检测 138 项中 76 项 present、62 项 missing；
> src/sage 下 570 个 .pyx 中 535 个已编译出扩展、35 个未编译。
> 数据来源：feature_inventory.log / missing_features.txt / unbuilt_modules.txt
> 已完成项见 STATUS.md 第 34–41 节、HANDOFF.md 第四节。

## A. 核心功能缺口（建议优先处理）

### A1. GAP 子系统（最大缺口）
- 未构建的 GAP 相关 Cython 模块：sage/libs/gap/{element,libgap,util}.pyx、
  sage/groups/libgap_wrapper.pyx、sage/groups/matrix_gps/group_element_gap.pyx、
  sage/groups/perm_gps/permgroup_element.pyx、sage/matrix/matrix_gap.pyx、
  sage/combinat/root_system/reflection_group_c.pyx、
  reflection_group_element.pyx、sage/combinat/enumeration_mod_permgroup.pyx、
  sage/coding/codecan/{autgroup_can_label,codecan}.pyx 等。
- 影响：sage.groups / sage.groups.perm_gps 不可用（PermutationGroup、
  AutomorphismGroup、群论相关 combinat/coding 代码）；依赖 GAP 的 doctest 失败。
- 现状：未移植。GAP 是大型 C 库（自带 autotools 构建体系），需要完整 MSVC
  移植或寻找 Windows 预编译 GAP 库；工作量最大。

### A2. Maxima / ECL（符号计算后端）
- sage/libs/ecl.pyx 未编译；sage.interfaces.maxima_lib 为 stub
  （NotImplementedError: sage.libs.ecl is not available）。
- 实测影响：integrate 走 sympy 回退可用；diff/factor/simplify? 中
  solve / simplify / limit / desolve 等依赖 Maxima 的调用失败。
- 现状：未移植。可选路径：Maxima 官方有 Windows 独立可执行版，可先接
  sage.interfaces.maxima（管道式）缓解；maxima_lib 需要 ECL 库移植。

### A3. POSIX-only 模块
- sage/misc/sage_ostools.pyx（当前在 misc/meson.build 中因 "Uses posix API"
  被显式跳过）：redirection/restore_cwd 等，导致 sage.misc.cython 等模块
  不可导入。
- sage/interfaces/process.pyx、sage/interfaces/sagespawn.pyx（依赖
  fork/pty/pselect）：expect 已用 WindowsSpawn 绕过；PALP 已用本地
  terminate() 绕过；其余调用点缺失。
- 现状：未移植；sage_ostools 可先补纯 Python 回退（have_program/restore_cwd
  容易实现），process/sagespawn 可考虑用 subprocess 兼容层替代。

### A4. 35 个未编译 Cython 模块（分类）
- GAP 相关：约 12 个（见 A1）。
- ECL/Maxima：sage/libs/ecl.pyx。
- 可选外部库：coxeter3、libbraiding（braiding）、libhomfly（homfly）、
  lcalc、libecm、sirocco、mcqd、rankwidth、givaro（pbori、element_givaro、
  hom_finite_field_givaro）。
- 平台/实现变体：matrix_cyclo_dense、matrix_modn_dense_float、
  matrix_modn_dense_double、matrix_rational_sparse、padic_relaxed_element、
  polynomial_zz_pex、sage_geometry/palp_normal_form（缺 libpalp）。
- 未编译模块直接 import 会报错（部分标准模块如 sage.misc.sage_ostools、
  matrix_cyclo_dense 也在此列），详见 unbuilt_modules.txt。

### A5. doctest 框架
- 现在只有进程内串行 forker（无 os.fork）：不支持并行（--parallel/-p 实际
  串行）、无 per-file timeout、无中断/超时杀进程。
- 可实现：Windows 下用 multiprocessing spawn 或 subprocess 每文件一个进程
  + 超时监控，重写 DocTestDispatcher 的 Windows 分支。

### A6. 终端/pty 语义（可选）
- pexpect 走 PopenSpawn（管道），没有 pty 的回显、行缓冲、SIGINT 到前台
  进程组等语义；Singular/TOPCOM 已为管道适配。
- 若要完整终端语义：用 ConPTY（CreatePseudoConsole，Win10 1809+）重写
  SageSpawn，需要 pywinpty 之类封装或自写 C 扩展。

### A7. 文档
- HTML 全量（81 reference + 31 main）已构建，但：
  - 用 --no-plot 构建：示例图（plot directive）未生成；
  - PDF 只验证了 en/faq（工具链已就绪，其余 111 本可用
    build_docs_batch.py pdf <manual> 逐本构建）；
  - 本地 MathJax 需要构建后跑 offline_mathjax.py（batch driver 仍带
    --use-cdns）；
  - 没有 sage -docbuild CLI 入口；sagemath_doc_html split feature 缺失。

### A8. CLI / 构建安装体系
- sage 启动器只有：-h/-v/-q/--simple-prompt/-V/-n/-c/file（外加本轮加的
  -t 拦截），没有 POSIX 版 sage 的 -i/--install、-sh、-b、-pip、--package、
  --docbuild、--upgrade 等。
- 构建是 conda env + meson-python editable（build/cp312，带
  sage-skip-rebuild 哨兵），不是上游 configure/make；没有 spkg 安装器，
  新依赖需手动下载 conda 包解包（conda_fetch.py 模式）。

### A9. sagemath split features
- 缺失的 "sage.xxx" 类 feature（sage.symbolic、sage.groups、sage.libs.gap、
  sage.libs.giac、sage.libs.linbox、sage_numerical_backends_coin、
  sagemath_doc_html）大多表示对应的 sagemath-* 拆分发行版未安装，
  其中 sage.libs.gap / sage.libs.giac / sage.libs.linbox 是真实组件缺失。

## B. 可选第三方组件（62 项 missing features 中的非核心部分）
- 可移植、值得补的小型库：coxeter3、libbraiding、libhomfly、lcalc、
  libecm、sirocco、mcqd、rankwidth、plantri、buckygen、benzene、csdp、
  flatter、brial、givaro/pbori、lrcalc_python、kenzo、rubiks、khoca、
  graph_genus、phitigra、jmol、info、ffmpeg、imagemagick、dot2tex、
  database_cubic_hecke、sloane_database（需网络数据）、regina、snappy。
- 外部程序/商业软件（不属于移植范围）：magma、maple、mathematica、matlab、
  octave、scilab、rpy2、macaulay2、gurobi、cplex、fricas、giac、mathics
  （需要外部可执行文件或商业 license）。
- 无意义项：32_bit（本 port 为 64 位）。
- 完整清单见 missing_features.txt（62 项）。

## C. 当前已可用的主要能力（对照）
- 数值/代数/多项式/PARI/FLINT/NTL/ec/meataxe/4ti2/nauty/igraph/PrimeCount、
  brial 除外；PPL/pplpy、Normaliz、cdd、lrs、PALP、TOPCOM、gfan、latte、
  msolve、tdlib、Singular（lib + CLI + pexpect）、threejs、tachyon、SAT
  （kissat/glucose/glucose-syrup/cryptominisat）、igraph 等（P0–P2 完成）。
- 数据库：Cremona/Jones/KnotInfo/Matroids/graphs/polytopes（含 4d Hodge4d，
  10.8GB 已装）。
- 文档：全量 HTML；离线 MathJax；graphviz；MiKTeX PDF 工具链。
- doctest：sage -t 串行可用（--serial 语义）。
- 工具链：graphviz dot、本地 MathJax、MiKTeX+latexmk_lite、pthreads-win32。

## D. 建议优先级（ROI）
1. 低工作量高价值：sage_ostools 纯 Python 回退、process.pyx 的 subprocess
   兼容层、matrix 变体/cyclo_dense 等标准模块补齐、sage CLI 的
   -i/-sh/-b/-docbuild 包装命令、全量 PDF 文档构建。
2. 中工作量：可选小库移植（coxeter3/braiding/homfly/lcalc/ecm/sirocco/
   mcqd/rankwidth/plantri/...）、doctest 并行+超时、--no-plot 文档重建。
3. 大工作量：GAP 移植（groups/permutation 全链路）、Maxima/ECL 移植、
   ConPTY/SageSpawn、sage/all.py 换回上游（需要前两项完成或完整 stub）。
