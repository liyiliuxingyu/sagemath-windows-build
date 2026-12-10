import os

def append(path, text):
    cur = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
    first = text.strip().split("\n")[0].strip()
    if first and first in cur:
        print("already:", os.path.basename(path))
        return
    with open(path, "a", encoding="utf-8", newline="\n") as fh:
        fh.write("\n" + text + "\n")
    print("appended:", os.path.basename(path))

append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\HANDOFF.md", "- **轮7（STATUS 112，最终）**：T59 完成——doctest 基线 282 runs / 196 ok / 22 expected / 64 classified（分类见 T59_DOCTEST_CLASSIFICATION EN+zh）；能力矩阵 139/106/33/0；CI PASS（doctor+verify+check_final 115.7s）。任务板 **72/72 全部完成**（T51–T70），移植目标达成；残留缺陷与后续工作已记录（函数域/drinfeld 栈溢出、PARI 有限域 AV、若干数值/格式差异、givaro/linbox 等可选库）。")

tasks_en = """
### Status update: task board complete (round 7)

All porting tasks T51-T70 are complete.  The doctest baseline covers
src/sage/misc, src/sage/structure, src/sage/rings and src/sage/matrix with a
categorised failure report (T59_DOCTEST_CLASSIFICATION.md).

Remaining work is tracked as residual defects / optional future work:
- function-field and drinfeld-module doctests crash with stack overflow
  (0xC0000409); PARI finite-field tests show access violations (0xC0000005);
- some numeric/format differences (PARI precision, hash values, finite-field
  order checks);
- optional libraries not available on win-64 (givaro/linbox/fflas,
  regina, kenzo, khoca, plantri/buckygen/benzene, csdp, flatter, giac ...);
- compiled GAP packages still need per-package MSVC module rebuilds;
- full plot-enabled rebuild of every manual is optional and machine-time
  intensive.
"""
tasks_zh = """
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
"""
append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\TASKS_REMAINING.en.md", tasks_en)
append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\TASKS_REMAINING.md", tasks_zh)
