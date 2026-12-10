# 下一次会话的交接说明（NEXT SESSION HANDOFF）

## 直接给新会话的启动提示（复制粘贴）

> 继续 SageMath 10.10 原生 Windows（MSVC）移植。先读
> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\STATUS.md 和 D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\VERIFICATION.md，
> 然后继续 P2 的 gfan 0.6.2 MSVC 构建（源码已下载解压在
> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\gfan_ex\gfan0.6.2）。沿用 TOPCOM 的移植流程：
> 先编 gfanlib 再编 src，使用 msvc 兼容头与 /STACK:268435456。
> 环境：conda env sage-dev，构建脚本 D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\run_fullbuild.bat。

## 环境与路径
- Sage 源码：D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src，构建：D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312
- conda 环境：D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev
- 构建脚本：D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\run_fullbuild.bat（日志 fullbuild.log）
- 移植工作区：D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\src（源码）、D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\build（构建）
- 兼容头惯例：msvc_compat.h（NOMINMAX、__attribute__、__builtin_*、POSIX 桩）
- 链接大栈参数：/STACK:268435456（kissat/glucose/PALP/TOPCOM 都需要）

## 已完成的重点（不要重做）
- P0：sage.all 1803 名字、QuadraticField、4ti2 原生、nauty、igraph、pycosat、
  primecountpy、完整数据库（Cremona/Jones/KnotInfo/Matroids/polytopes）
- P1：cddlib、meataxe、eclib、fplll+fpylll（全部 MSVC 原生）
- P2 已完成：Normaliz/PyNormaliz、threejs、tachyon（3D PNG）、
  SAT（cryptominisat/glucose/kissat）、lrs、PALP、TOPCOM（56 个程序）
- 关键补丁位置：STATUS.md 各节记录了 meson 修改点、Sage 源码补丁
  （matrix_space.py、matrix_gfpn_dense.pyx、dimacs.py、lattice_polytope.py、
  polyhedron/parent.py、sl2z.hpp、farey.cpp 等）

## 2026-12-04 结束时的进行中任务：gfan 0.6.2
- 源码：D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\gfan_ex\gfan0.6.2
  - src/ 342 个文件，gfanlib/ 4 个子目录，GNU Makefile 工程
- 计划：
  1. 编 gfanlib（C++，依赖 GMP；用 cl /std:c++17 /EHsc + msvc_compat.h）
  2. 编 src/，逐个修复 GNU/POSIX 兼容问题（属性、getopt、unistd、VLA 等）
  3. 链接 gfan.exe（/STACK:268435456，链接 env\Library\lib\gmp.lib）
  4. 安装到 env\Library\bin，测试 gfan --help 与示例
  5. 检查 sage.features.gfan 是否为 True

## 之后待办（按建议顺序）
1. gfan
2. latte-integrale（cddlib lib + scdd_gmp/redcheck_gmp 已建好，见 STATUS 第 22 节）
3. msolve（需要 FLINT 头兼容层，见 STATUS 第 23 节）
4. tdlib
5. PPL（最大项）
6. sagemath 文档构建
7. 可选：glucose-syrup（pthread）、gfan 完成后重跑 check_final.py 回归

## 验证命令
- 全量重建：cmd /c D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\run_fullbuild.bat
- 快速回归：python D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\test_p1_final.py 等脚本
- 关键回归脚本目录：D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\test_*.py + run_*.bat
