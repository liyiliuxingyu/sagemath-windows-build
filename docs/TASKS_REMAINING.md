# Sage 10.10 原生 Windows 移植 — 剩余任务编号清单（2026-12-05）

> 用法：任务编号 `T01…T32` 可直接用于后续排期/提交说明/对话引用。
> 前置状态：P0–P2 库、Singular/TOPCOM、全量 HTML 文档、离线 MathJax、
> graphviz、MiKTeX PDF 工具链、glucose-syrup、4d polytopes 数据、
> sage -t 串行 forker 均已完成（见 STATUS.md 34–41 节）。
> 依据：feature 扫描 138 项（76 present / 62 missing）、570 个 .pyx（535 已编译 / 35 未编译）。

## 优先级图例
- P0：阻塞较多功能，建议先做；P1：重要但可并行/延后；P2：可选项。
- 工作量：S（≤0.5 天）、M（0.5–2 天）、L（≥2 天，含大库移植）。

## A. 核心运行时缺口

| 编号 | 任务 | 内容与验收 | 依赖 | 量级 | 优先级 |
|---|---|---|---|---|---|
| T01 | GAP 移植方案与可行性 | 获取 GAP 源码/Windows 预编译库，评估 MSVC 构建或二进制链接方案；产出可行方案与原型 | — | L | P0 |
| T02 | 构建 GAP Cython 绑定 | 编译 sage/libs/gap/{element,libgap,util}、groups/libgap_wrapper、matrix_gap 等；import 成功 | T01 | L | P0 |
| T03 | 恢复置换群子系统 | permgroup_element、PermutationGroup/AutomorphismGroup 可用；GAP 相关 doctest 通过 | T02 | L | P0 |
| T04 | Maxima 可执行版接入 | 接入 Maxima Windows 版（管道式 sage.interfaces.maxima）；solve/simplify/limit 有可用路径或明确回退 | — | M | P1 |
| T05 | ECL/maxima_lib 移植 | 编译 sage/libs/ecl；maxima_lib 可用（可选，T04 满足后降级） | T04 | L | P2 |
| T06 | sage_ostools 纯 Python 回退 | 实现 have_program/restore_cwd/redirection/open_unique；sage.misc.cython 可导入 | — | S | P0 |
| T07 | process 兼容层 | subprocess 版 Popen/terminate/ContainChildren，替换调用点；PALP 等不再依赖本地 hack | — | S | P0 |
| T08 | sagespawn 兼容实现 | subprocess 兼容层或 ConPTY 版 SageSpawn；expect 不再只靠 WindowsSpawn 特例 | T07 | M | P1 |
| T09 | ConPTY 完整 pty 语义（可选） | 用 CreatePseudoConsole 重写 SageSpawn，回显/信号/行缓冲接近 POSIX | T08 | M/L | P2 |

## B. 未编译 Cython 模块（35 个）

| 编号 | 任务 | 内容与验收 | 依赖 | 量级 | 优先级 |
|---|---|---|---|---|---|
| T10 | 35 个未编译模块逐一分类 | 每个模块定“补构建/Python 回退/明确不支持”；输出清单与结论 | — | S | P0 |
| T11 | 标准模块补齐 | matrix_cyclo_dense、matrix_modn_dense_float/double、matrix_rational_sparse、padic_relaxed_element、polynomial_zz_pex、palp_normal_form 可导入/可用 | T10 | M | P1 |
| T12a | coxeter3 移植 | libs/coxeter3 coxeter.pyx 构建，doctest 通过 | T10 | M | P2 |
| T12b | libbraiding / libhomfly 移植 | braiding.pyx、homfly.pyx 构建并验证 | T10 | M | P2 |
| T12c | lcalc / libecm 移植 | lcalc_Lfunction.pyx、libecm.pyx 构建并验证 | T10 | M | P2 |
| T12d | sirocco / mcqd / rankwidth 移植 | 对应 pyx 构建并验证 | T10 | M | P2 |
| T13 | 其他可选库/程序 | plantri/buckygen/benzene/csdp/flatter/brial/givaro(pbori)/lrcalc_python 按需补 | T10 | M/L | P2 |
| T14 | 外围可选组件 | kenzo/rubiks/khoca/graph_genus/phitigra/jmol/info/ffmpeg/imagemagick/dot2tex 按需接入 | T10 | M | P2 |
| T15 | 数据/大库 | database_cubic_hecke、sloane_database、regina、snappy 数据与库 | — | M/L | P2 |

## C. doctest 与终端

| 编号 | 任务 | 内容与验收 | 依赖 | 量级 | 优先级 |
|---|---|---|---|---|---|
| T16 | Windows doctest dispatcher 重写 | 每文件独立进程（spawn/subprocess）+ 超时/中断；替代串行 in-process | — | M | P1 |
| T17 | 并行 doctest | 多进程池（受 4GB 内存限制，默认 2–4 并发）；验证 nthreads 参数 | T16 | M | P1 |
| T18 | 全量/分批回归 | 对 src/sage 分批跑 sage -t，产出通过/期望失败清单并归档 | T16 | L（机器时间） | P2 |

## D. 文档、CLI 与构建体系

| 编号 | 任务 | 内容与验收 | 依赖 | 量级 | 优先级 |
|---|---|---|---|---|---|
| T20 | 全量 PDF 文档 | 112 本按批构建（SAGE_LATEX_ENGINE=pdflatex），校验 PDF 生成 | T24/现有工具链 | M（机器时间） | P1 |
| T21 | 文档 plot 指令恢复 | 去掉 --no-plot 重新构建，逐本确认 plot 图生成、失败项清单 | MiKTeX/matplotlib | M | P2 |
| T22 | 离线 MathJax 集成进流程 | batch driver 支持本地 MathJax 或构建后自动跑 offline_mathjax.py | — | S | P1 |
| T23 | sage CLI 补齐 POSIX 命令 | -i/--install、-sh、-b、-pip、--package、--docbuild、--upgrade、帮助文本含 -t | — | M | P1 |
| T24 | sage -docbuild 接入 | sage -docbuild 调用 sage_docbuild（等价 python driver） | T23 | S | P1 |
| T25 | Windows 版 sage -i 实现 | 基于 conda_fetch + 包登记，或明确“不支持”的友好报错 | T23 | M/L | P2 |
| T26 | 标准化构建脚本/文档 | 一键增量构建、清理、验证；README/CI 化 | — | M | P2 |
| T27 | sagemath_doc_html 打通（可选） | 文档安装为可分发包/feature 为 True | T24 | S | P2 |

## E. 其他

| 编号 | 任务 | 内容与验收 | 依赖 | 量级 | 优先级 |
|---|---|---|---|---|---|
| T28 | sage/all.py 上游化 | 逐步换回上游 sage/all.py（需 GAP/Maxima/ECL 等完成或完整 stub） | T02/T05 | L | P2 |
| T29 | Jupyter 集成完善 | jupyterlab 缺失补装；sage -n jupyter 验证与 kernelspec 注册 | — | S/M | P2 |
| T30 | 构建/内存策略固化 | 4GB 内存下的分批/串行策略文档化（docs/doctest/build） | — | S | P2 |
| T31 | 4d 数据可选迁移 | 10.8GB Hodge4d 支持 POLYTOPE_DATA_DIR 外置/符号链接，减轻 env 体积 | — | S | P2 |
| T32 | 文档/验收总表 | 最终能力矩阵（可用/不可用/原因）与 STATUS 汇总更新 | 全部 | S | 收尾 |

## 明确不移植（外部依赖/商业软件，仅记录，不占编号）
magma、maple、mathematica、matlab、octave、scilab、rpy2、macaulay2、
gurobi、cplex、fricas、giac、mathics（需外部程序/许可证）；
32_bit（本 port 为 64 位）。

## 建议执行顺序
1. **第一波（低成本）**：T06、T07、T10、T22、T24、T23（部分）、T31、T32。
2. **第二波（重要）**：T04、T11、T20、T16、T17、T12a–T12d 选 1–2 个。
3. **第三波（大工程）**：T01→T02→T03（GAP）、T05、T18、T25、T26。
4. **按需**：T08/T09、T13–T15、T21、T27–T30。


### 状态更新：任务板已全部完成（轮 7）

T51–T70 全部移植任务已完成。doctest 基线覆盖 src/sage/misc、
src/sage/structure、src/sage/rings 与 src/sage/matrix，并产出分类失败报告
（T59_DOCTEST_CLASSIFICATION.md）。

剩余工作作为残留缺陷/可选后续项跟踪：
- 函数域与 drinfeld 模块 doctest 栈溢出崩溃（0xC0000409）；部分 PARI 有限域
  测试出现访问冲突（0xC0000005）；
- 少量数值/格式差异（PARI 精度、hash 值、有限域阶检查）；
- win-64 不可用的可选库（givaro/linbox/fflas、regina、kenzo、khoca、
  plantri/buckygen/benzene、csdp、flatter、giac 等）；
- 编译型 GAP 包仍需逐包 MSVC 重建模块；
- 全部手册带图重建为可选、机器时间密集的后续项。

