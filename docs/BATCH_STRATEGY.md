# 4GB 内存环境下 Sage 10.10 Windows 移植的构建/测试分批策略（T30）

机器条件：4 GB RAM、Windows 10/11 x64、无 WSL/Cygwin/MSYS2/MinGW，MSVC 2019 + clang-cl。

## 1. 原生构建（-j1）
- 一律使用 run_fullbuild.bat：meson compile -C build/cp312 -j 1（内部先 vcvars64 + 激活
  sage-dev + LIB/INCLUDE 指向 conda 的 Library）。
- 修改 meson.build 后需要 meson setup --reconfigure build/cp312 + meson compile：
  reconfigure 会重新生成全部 1666 个 target，约 5–8 分钟；脚本 reconfigure.bat。
- 不要并行多个 meson/ninja 实例；4 GB 下两个编译进程就可能触发换页。

## 2. HTML 文档（doc-html / inventory）
- 使用 build_docs_batch.py（单进程批量，避免每本手册重导入 Sage 的 3–4 分钟开销）。
- 分批大小：
  - inventory：40 本/进程（内存占用低）；
  - HTML：8 本/进程（Sphinx autodoc 峰值可达 ~1.4 GB；20 本/进程曾经峰值 1.4 GB+ 并需要
    重启；8 本是实测稳定值）。
- 选项：--use-cdns（之后自动离线化 MathJax，见下）、--no-plot、--keep-going、
  --no-prune-empty-dirs。
- 构建后 build_docs_batch.py 自动执行 localize_mathjax()：把新构建页面的 MathJax 脚本改
  为 html/_static/mathjax 相对路径（SAGE_DOCS_OFFLINE_MATHJAX=0 可关闭）。
- 大批量任务使用后台 job + 日志（docs_build/*.log），失败清单从日志的 BATCH_FAILURES
  行解析，再用 rerun_failed_docs.py 重跑。

## 3. PDF 文档
- 工具链：MiKTeX 24.4 portable（D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\tex-alt）+ latexmk_lite.py，
  SAGE_LATEX_ENGINE=pdflatex。
- 每本手册单独构建：python build_docs_batch.py pdf <manual>；en/faq 实测约 9 分钟。
- 不要在 HTML 大批量构建同时跑 PDF（两个 Sage 进程 + Sphinx 会超内存）。

## 4. doctest（sage -t）
- Windows 上只有进程内串行 forker：一次跑一个文件/模块；目录会串行展开。
- 内存占用低于 Sphinx，可与轻量任务并行，但不要同时跑两个 Sage doctest 进程。
- 已知 GAP 相关模块会失败（环境缺失），属预期，不是 runner 问题。

## 5. 数据与工具位置
- graphviz：D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\graphviz（PATH 由 activate.d 注入）
- MiKTeX：D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\tex-alt
- pthreads-win32：D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pthreads
- conda 包解包根目录：D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\（pkgs、build、perl、tex-alt…）
- 4d polytopes 数据（11 GB）：D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\sage-data\reflexive_polytopes，
  通过 activate.d 的 POLYTOPE_DATA_DIR 指向（不再占用 env\share）。
- MathJax：env\share\mathjax（23 MB），文档 html/_static/mathjax 为副本。

## 6. 常用脚本
| 脚本 | 用途 |
|---|---|
| run_fullbuild.bat | 增量 meson 编译（-j1） |
| reconfigure.bat | meson reconfigure + compile（meson.build 变更后） |
| build_docs_batch.py | 批量构建手册（html/inventory/pdf） |
| build_docs_html2.bat / finish_docs.bat | 全量 HTML 收尾 |
| build_docs_batch.py pdf <manual> | 单本 PDF |
| rerun_failed_docs.py | 重跑日志中失败的手册 |
| offline_mathjax.py | 全量离线化（batch driver 已内置增量版） |
| final_verify.py / run_final_verify.bat | 功能回归（ALL CHECKS PASSED） |
| conda_fetch.py | 从 conda-forge 下载 .conda 包并解包到独立目录（不装 conda 环境） |
| feature_inventory.py | 统计当前可用/缺失的 Sage features |

## 7. 注意事项
- 不要用 mamba/conda 安装编译依赖（会改动 env 并可能移除 gmp/flint/ntl/pari）。
- 长时间任务放后台 job，避免阻塞交互；4 GB 下同时最多 2 个重负载进程。
- 文档/数据写入 D 盘；env 体积尽量保持小（数据外置到 D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\sage-data）。
