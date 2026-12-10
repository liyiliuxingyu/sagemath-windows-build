# 使用指南

中文翻译版。英文原版：[USAGE.md](USAGE.md)。

## 1. 激活环境

```bat
call D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat
set PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%    REM 仅 GAP 测试/Exec 需要
```

`env_sage_dev.bat` 会执行 `vcvars64`（MSVC include/lib）、设置 sage-dev 的
CONDA_PREFIX、PYTHONUTF8，并运行 activate.d 脚本（SAGE_DOC、POLYTOPE_DATA_DIR、
graphviz/MiKTeX 路径）。**不要用普通 `conda activate`**：`cython()`、GAP、GP 都依赖
MSVC 环境。

## 2. 运行 Sage

```bat
sage --version
sage -c "print(factor(2024))"
sage -t --serial src/sage/interfaces/gap.py
sage --docbuild en/faq html
```

## 3. 移植工具（`port.py`）

```bat
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python port.py doctor           REM 工具链自检
python port.py verify --quick  REM 导入 + 关键 feature
python port.py verify --full   REM 运行 run_final_verify.bat
python port.py build           REM 增量重编（run_fullbuild.bat）
python port.py clean           REM ninja clean（build/cp312）
python port.py docs --what html --name en/faq
python port.py pdf --name en/faq
```

## 4. 验证脚本

```bat
cmd /c D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\run_verify.bat   REM doctor + quick verify + check_final + doctest 样本
python D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\check_final.py    REM 31 项功能检查，约 2-4 分钟
```

`check_final.py` 每项有超时（默认 180s）、内存守卫，结果写入
`check_final_results.json`。预期 30/31 通过；唯一固定失败是
`interfaces_maxima`（外部 `maxima` 可执行文件缺失；`maxima_lib` 可用）。

## 5. doctest 基线驱动（`run_doctest_baseline.py`）

```bat
python run_doctest_baseline.py --include src/sage/misc --timeout 900 --tag batch1
python run_doctest_baseline.py --include src/sage/structure --timeout 900 --tag batch2
python run_doctest_baseline.py --include src/sage/rings --timeout 900 --tag batch3
```

- 可续跑：状态在 `doctest_baseline_state.json`，已记录文件自动跳过；
  `--rerun-failed` 只重跑失败文件。
- 每文件独立运行、单独超时（用 `taskkill /F /T` 杀进程树），日志在
  `doctest_baseline_logs/`，汇总报告写到 `T18_REGRESSION_auto.md`。
- **不要**用 subprocess PIPE 捕获 doctest（会 0xC0000409）；驱动已改为文件重定向。

## 6. 文档构建

```bat
set SAGE_DOCBUILD_SKIP_SOURCES=1   REM 复用已生成的源
set SAGE_DOCS_PLOTS=1              REM 启用 plot 指令（默认 --no-plot）
python build_docs_batch.py html en/faq
python build_docs_batch.py pdf fr/tutorial
```

- 输出：`D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\src\doc\{html,pdf}`。
- HTML 的 MathJax 会自动本地化（离线可用）；PDF 使用 `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\tex-alt`
  便携 MiKTeX 的 lualatex。
- 法语 PDF 需要 `hyph-utf8`（已安装）与 french.ldf 回退补丁；日语/中文 PDF 需要
  pLaTeX2e/CJK 引擎，MiKTeX 24.4 不提供。

## 7. 能力清单

```bat
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python build_capability.py        REM 写 capability_matrix.json
python format_capability.py       REM 写 CAPABILITY_MATRIX.md
```

最近基线：139 features，105 present，34 absent，0 errors。

## 8. 重新构建环境（重要）

- 增量编译：`cmd /c run_fullbuild.bat`（meson，-j1）。
- 修改 `meson.build` 后：`reconfigure.bat`（全量 reconfigure 约 5-8 分钟）。
- **重装/重新配置 editable hook 后必须重跑** `python patch_editable_loader.py`，
  否则 `import sage.all` 会变成约 250s。
- libSingular 重链：必须用 `libpolys_rebuild\libpolys_new.lib` +
  `kernel_rebuild\libkernel_new.lib`，并使用**完整 MSVC link.exe 路径**
  （GAP runtime 的 Cygwin `link.exe` 会遮蔽它，已改名 `link.exe.bak`，不要恢复）。

## 9. 故障排查

| 现象 | 原因/处理 |
|---|---|
| `import sage.all` 很慢 | editable loader 补丁丢失 -> 重跑 `patch_editable_loader.py` |
| 链接错误 0xC0000135 | `link.exe` 不对（GAP runtime）或 conda 激活覆盖 vcvars -> 用 env_sage_dev.bat + 完整 MSVC 路径 |
| doctest 0xC0000409 | 用 PIPE 捕获 -> 改为文件重定向 |
| `~/.sage/cache` 偶发 FileNotFoundError | 多个 Sage 进程并发 -> 串行运行 |
| GAP 启动失败 | 把 `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc` 加入 PATH |
| GP/galdata 报错 | 确认 `D:/sn/winports/pari-data/share/pari` 存在（GP_DATA_DIR） |
| 法语 PDF 失败 | 安装 hyph-utf8 + `patch_french_ldf.py` |
| 日语/中文 PDF 失败 | MiKTeX 24.4 无 pLaTeX/CJK 引擎 |
| `interfaces_maxima` 失败 | 缺外部 maxima；改用 `maxima_lib` |

## 10. 路径/环境变量

- SAGE_ROOT `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10`，构建目录 `build/cp312`
- PORT_DIR `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port`，原生库 `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports`
- GAP runtime `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\runtime\opt\gap-4.16.1`
- PARI/GP `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pari-gcc`；galdata `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pari-data`
- MiKTeX `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\tex-alt`；graphviz `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\graphviz`
- `POLYTOPE_DATA_DIR` -> `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\sage-data\reflexive_polytopes`
- `MESONPY_EDITABLE_SKIP` -> `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312`


## 11. 预期失败 / expected 列表

- doctest_baseline_expected.json：相对路径.py -> 原因 的字典。基线驱动遇到
  其中列出的文件失败时标记状态为 expected 并记录原因；汇总中 expected=N 与
  fail/timeout=M 分开显示。
- check_final.py：文件顶部 EXPECTED 字典（当前为 interfaces_maxima）；expected
  检查按通过计数并附说明。
- 修改状态后重新生成报告：python regen_t18_report.py

