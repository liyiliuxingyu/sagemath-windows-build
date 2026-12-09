# Bilingual documentation index / 双语文档索引

Rule: every explanation/usage document must exist as an **English original**
and a **Chinese translation**.  New documents must be added here and in both
languages.

规则：所有说明文档/使用文档必须同时提供**英文原版**与**中文翻译版**；新增文档
必须同步双语并登记到本索引。

## Core documents / 核心文档

| English | 中文 | Content / 内容 |
|---|---|---|
| [README.md](README.md) | [README.zh-CN.md](README.zh-CN.md) | project overview, quick start, layout, patches / 项目概览、快速开始、布局、关键补丁 |
| [USAGE.md](USAGE.md) | [USAGE.zh-CN.md](USAGE.zh-CN.md) | detailed usage: env, commands, doctests, docs, troubleshooting / 详细使用：环境、命令、doctest、文档、故障排查 |
| [ENVIRONMENT.md](ENVIRONMENT.md) | [ENVIRONMENT.zh-CN.md](ENVIRONMENT.zh-CN.md) | validated environment, patch inventory, limitations / 已验证环境、补丁清单、限制 |
| [LIMITATIONS.md](LIMITATIONS.md) | [LIMITATIONS.zh-CN.md](LIMITATIONS.zh-CN.md) | known limitations with reasons/workarounds / 已知限制、原因与规避 |
| [PORT_BUILD.md](PORT_BUILD.md) | [PORT_BUILD.zh-CN.md](PORT_BUILD.zh-CN.md) | build/clean/verify orchestration / 构建、清理、验证编排 |
| [BATCH_STRATEGY.en.md](BATCH_STRATEGY.en.md) | [BATCH_STRATEGY.md](BATCH_STRATEGY.md) | 4 GB memory batching strategy (English added T70) / 4GB 内存分批策略 |
| [HANDOFF.en.md](HANDOFF.en.md) | [HANDOFF.md](HANDOFF.md) | session handoff (English added T70) / 会话交接 |
| [STATUS.en.md](STATUS.en.md) | [STATUS.md](STATUS.md) | porting status/history (English summary) / 移植状态与完整历史 |
| [TASKS_REMAINING.en.md](TASKS_REMAINING.en.md) | [TASKS_REMAINING.md](TASKS_REMAINING.md) | residual tasks/future work / 剩余任务与后续工作 |
| [CAPABILITY_MATRIX.md](CAPABILITY_MATRIX.md) | [CAPABILITY_MATRIX.zh-CN.md](CAPABILITY_MATRIX.zh-CN.md) | generated 139-feature capability matrix / 生成的能力矩阵与中文摘要 |
| [LINBOX_PORT_ASSESSMENT.md](LINBOX_PORT_ASSESSMENT.md) | [LINBOX_PORT_ASSESSMENT.zh-CN.md](LINBOX_PORT_ASSESSMENT.zh-CN.md) | linbox/givaro/fflas port assessment / linbox 等线性代数库移植评估 |
| [PACKAGING_ASSESSMENT.md](PACKAGING_ASSESSMENT.md) | [PACKAGING_ASSESSMENT.zh-CN.md](PACKAGING_ASSESSMENT.zh-CN.md) | packaging/distribution assessment + portable launcher / 打包分发评估 |
| [PORTABLE_BUNDLE.md](PORTABLE_BUNDLE.md) | [PORTABLE_BUNDLE.zh-CN.md](PORTABLE_BUNDLE.zh-CN.md) | portable bundle layout/steps/verification / 可搬移打包布局、步骤与验证 |
| [T59_DOCTEST_CLASSIFICATION.md](T59_DOCTEST_CLASSIFICATION.md) | [T59_DOCTEST_CLASSIFICATION.zh-CN.md](T59_DOCTEST_CLASSIFICATION.zh-CN.md) | doctest baseline failure classification / doctest 基线失败分类 |
| [T76_GIVARO_REPORT.md](T76_GIVARO_REPORT.md) | [T76_GIVARO_REPORT.zh-CN.md](T76_GIVARO_REPORT.zh-CN.md) | Givaro MSVC build report / Givaro MSVC 构建报告 |
| [T78_OPTIONAL_LIBS.md](T78_OPTIONAL_LIBS.md) | [T78_OPTIONAL_LIBS.zh-CN.md](T78_OPTIONAL_LIBS.zh-CN.md) | optional-library screening results / 可选库筛查结果 |
| [T77_GAP_MODULES.md](T77_GAP_MODULES.md) | [T77_GAP_MODULES.zh-CN.md](T77_GAP_MODULES.zh-CN.md) | compiled GAP package modules (MSVC) report / GAP 编译型包模块报告 |
| [T75_DOCTEST_DIFFERENCES.md](T75_DOCTEST_DIFFERENCES.md) | [T75_DOCTEST_DIFFERENCES.zh-CN.md](T75_DOCTEST_DIFFERENCES.zh-CN.md) | doctest difference triage and disposition / doctest 差异分类与处置 |
| [T79_PLOT_PDFS.md](T79_PLOT_PDFS.md) | [T79_PLOT_PDFS.zh-CN.md](T79_PLOT_PDFS.zh-CN.md) | plot-enabled English manual PDFs / 带图英文手册 PDF |
| [T86_GIVARO_INTEGRATION.md](T86_GIVARO_INTEGRATION.md) | [T86_GIVARO_INTEGRATION.zh-CN.md](T86_GIVARO_INTEGRATION.zh-CN.md) | Givaro library integration into Sage / Givaro 库接入 Sage |
| [T87_CRASH_FIXES.md](T87_CRASH_FIXES.md) | [T87_CRASH_FIXES.zh-CN.md](T87_CRASH_FIXES.zh-CN.md) | remaining stack-overflow crash fixes / 剩余栈溢出崩溃修复 |
| [T88_AV_FIXES.md](T88_AV_FIXES.md) | [T88_AV_FIXES.zh-CN.md](T88_AV_FIXES.zh-CN.md) | remaining access-violation fixes (NTL fallback) / 剩余访问冲突修复（NTL 回退） |
| [T89_GAP_MODULES.md](T89_GAP_MODULES.md) | [T89_GAP_MODULES.zh-CN.md](T89_GAP_MODULES.zh-CN.md) | compiled GAP package modules: ABI conclusion and Gauss fallback / GAP 编译包模块：ABI 结论与 Gauss 回退 |
| [T90_PORTABLE_VERIFY.md](T90_PORTABLE_VERIFY.md) | [T90_PORTABLE_VERIFY.zh-CN.md](T90_PORTABLE_VERIFY.zh-CN.md) | portable bundle real relocation test and verification integration / 可搬移打包真实迁移测试与验证集成 |
| [UNFINISHED_LIST.md](UNFINISHED_LIST.md) | [UNFINISHED_LIST.zh-CN.md](UNFINISHED_LIST.zh-CN.md) | residual unfinished work list / 未修完工作清单 |

## Generated artifacts / 生成物（not translated / 不翻译）

- `T18_REGRESSION_auto.md`, `CAPABILITY_MATRIX.md`, `check_final_results.json`,
  `doctest_baseline_state.json`, `doctest_baseline_logs/`, `ci_report.json`.
- Historical `statusNN.md` fragments and build/doc logs are working notes/data,
  not user-facing documents; they are intentionally single-language.
- 历史 `statusNN.md` 片段与构建/文档日志属于工作记录/数据，不要求翻译。

## Maintenance rule / 维护规则

1. Add English file and Chinese file in the same change set.
2. Keep the same section structure in both languages.
3. Link each file to its counterpart at the top.
4. Register the pair in this index.

1. 英文文件与中文文件同批提交。
2. 两种语言保持相同章节结构。
3. 每篇文档顶部互相链接对应语言版本。
4. 在本索引登记文档对。
| T91 | [T91_GAP_FIX.md](T91_GAP_FIX.md) | [T91_GAP_FIX.zh-CN.md](T91_GAP_FIX.zh-CN.md) | GAP/libgap 初始化崩溃修复 / GAP/libgap init crash fix |
| survey | [SURVEY_REMAINING_ISSUES.md](SURVEY_REMAINING_ISSUES.md) | [SURVEY_REMAINING_ISSUES.zh-CN.md](SURVEY_REMAINING_ISSUES.zh-CN.md) | 剩余问题调查与 multi-modular LLP64 修复 / remaining-issues sweep and multi-modular LLP64 fix |
| fflas-linbox | [FFLAS_LINBOX_PORT_PROGRESS.md](FFLAS_LINBOX_PORT_PROGRESS.md) | [FFLAS_LINBOX_PORT_PROGRESS.zh-CN.md](FFLAS_LINBOX_PORT_PROGRESS.zh-CN.md) | FFLAS/LinBox 原生移植进展（头文件 clang-cl 编译通过） / FFLAS/LinBox native port progress |
| T92 | [T92_FFLAS_LINBOX_MODULES.md](T92_FFLAS_LINBOX_MODULES.md) | [T92_FFLAS_LINBOX_MODULES.zh-CN.md](T92_FFLAS_LINBOX_MODULES.zh-CN.md) | 原生 FFLAS/LinBox 模块完成 / native FFLAS/LinBox modules completed |
| T93 | [T93_WHEEL.md](T93_WHEEL.md) | [T93_WHEEL.zh-CN.md](T93_WHEEL.zh-CN.md) | 自包含 Windows wheel / self-contained Windows wheel |
| WHEEL_VERSIONS | [WHEEL_VERSIONS.md](WHEEL_VERSIONS.md) | [WHEEL_VERSIONS.zh-CN.md](WHEEL_VERSIONS.zh-CN.md) | 各 Python 版本 wheel 可行性 / wheel availability by Python version |
| T94 | [T94_MULTIPYTHON.md](T94_MULTIPYTHON.md) | [T94_MULTIPYTHON.zh-CN.md](T94_MULTIPYTHON.zh-CN.md) | 多 ABI（3.12/3.13/3.14）wheel 进展 / multi-ABI wheel progress |
