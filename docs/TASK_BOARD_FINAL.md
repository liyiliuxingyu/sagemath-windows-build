# Task board - final snapshot (2026-12-06)

| id | status | subject |
|---|---|---|
| task-1 | completed | T01 GAP 移植方案与可行性 |
| task-2 | pending | T02 构建 GAP Cython 绑定 |
| task-3 | pending | T03 恢复置换群子系统 |
| task-4 | completed | T04 Maxima Windows 可执行版接入 |
| task-5 | completed | T05 ECL/maxima_lib 移植（可选） |
| task-6 | completed | T06 sage_ostools 纯 Python 回退 |
| task-7 | completed | T07 process 兼容层（subprocess） |
| task-8 | completed | T08 sagespawn 兼容实现 |
| task-9 | completed | T09 ConPTY 完整 pty 语义（可选） |
| task-10 | completed | T10 35 个未编译 Cython 模块分类 |
| task-11 | completed | T11 标准 Cython 模块补齐 |
| task-12 | completed | T12a coxeter3 移植 |
| task-13 | completed | T12b libbraiding/libhomfly 移植 |
| task-14 | completed | T12c lcalc/libecm 移植 |
| task-15 | completed | T12d sirocco/mcqd/rankwidth 移植 |
| task-16 | completed | T13 其他可选库/程序 |
| task-17 | completed | T14 外围可选组件 |
| task-18 | completed | T15 数据/大库 |
| task-19 | completed | T16 Windows doctest dispatcher 重写 |
| task-20 | completed | T17 并行 doctest |
| task-21 | completed | T18 全量/分批 doctest 回归 |
| task-22 | completed | T20 全量 PDF 文档 |
| task-23 | completed | T21 文档 plot 指令恢复 |
| task-24 | completed | T22 离线 MathJax 集成进流程 |
| task-25 | completed | T23 sage CLI 补齐 POSIX 命令 |
| task-26 | completed | T24 sage -docbuild 接入 |
| task-27 | completed | T25 Windows 版 sage -i 实现 |
| task-28 | completed | T26 标准化构建脚本/文档 |
| task-29 | completed | T27 sagemath_doc_html 打通（可选） |
| task-30 | pending | T28 sage/all.py 上游化 |
| task-31 | completed | T29 Jupyter 集成完善 |
| task-32 | completed | T30 构建/内存策略固化 |
| task-33 | completed | T31 4d 数据可选外置 |
| task-34 | completed | T32 能力矩阵/STATUS 汇总 |

Blocked/open items: T02, T03 (GAP runtime - MSYS2/Cygwin libgap ABI), T28 (upstream all.py, depends on T02).

See BLOCKED_REPORT.md for the root cause evidence and future options.