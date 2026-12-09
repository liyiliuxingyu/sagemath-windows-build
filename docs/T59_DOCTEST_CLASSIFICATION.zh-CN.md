# T59 doctest 基线失败分类

中文翻译版。英文原版：[T59_DOCTEST_CLASSIFICATION.md](T59_DOCTEST_CLASSIFICATION.md)。

## 汇总

| 状态 | 数量 |
|---|---|
| ok（通过） | 196 |
| expected（已记录的环境/可选库原因） | 22 |
| crash 0xC0000409（栈溢出/深度递归） | 19 |
| crash 0xC0000005（访问冲突） | 13 |
| timeout（超时 900 秒） | 4 |
| aborted（rc=3，无完整输出） | 7 |
| test-fail（数值/格式差异） | 21 |
| **合计** | **282** |

## 分类说明

1. **expected**：需要仅 POSIX 的模块、缺失可选库（givaro、maxima 等）或已知预先存在差异的文件；原因见 doctest_baseline_expected.json。
2. **crash-stack（0xC0000409）**：函数域/drinfeld 模块等测试中出现深度递归/栈溢出，属残留缺陷（未标记为 expected）。
3. **crash-av（0xC0000005）**：部分 PARI 有限域测试文件出现访问冲突，属残留缺陷。
4. **timeout**：本机上 doctest 超过 900 秒（重型符号计算）；必要时可加大超时重跑。
5. **aborted（rc=3）**：进程在打印汇总前退出（complex_double/mpc/mpfr、drinfeld_module 等）。
6. **test-fail**：少量数值/格式差异（PARI 精度、hash 值、有限域阶检查），属残留兼容性差异。

完整逐文件清单见英文原版报告的表格。
