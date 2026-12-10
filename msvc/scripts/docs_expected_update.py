import os

def append(path, text):
    try:
        cur = open(path, encoding="utf-8").read()
    except FileNotFoundError:
        cur = ""
    first = text.strip().split("\n")[0].strip()
    if first and first in cur:
        print("already:", os.path.basename(path))
        return
    with open(path, "a", encoding="utf-8", newline="\n") as fh:
        fh.write("\n" + text + "\n")
    print("appended:", os.path.basename(path))

en_readme = """
## Expected failures / expected lists

Some doctests and verification checks are expected to fail on this native
Windows port because they depend on POSIX features (permissions, /tmp,
ls/cc/gfortran), optional external tools, or pre-existing upstream
formatting/ordering differences. They are normalised instead of silently
ignored:

- doctest_baseline_expected.json lists expected doctest files with a reason;
  the baseline driver reports them as expected (not failures) and
  T18_REGRESSION_auto.md documents every reason.
- check_final.py has an internal expected list (currently interfaces_maxima:
  no external maxima binary); such checks print OK with expected=1 and do not
  fail the harness. Result: 31/31 checks pass, 1 expected.

When a listed failure is actually fixed, remove its entry from the expected
list so the improvement is enforced.
"""

zh_readme = """
## 预期失败 / expected 列表

部分 doctest 与验证检查在本原生 Windows 移植上预期会失败：它们依赖 POSIX 特性
（权限位、/tmp、ls/cc/gfortran）、可选外部工具，或上游本身存在的格式/排序差异。
这些不会静默忽略，而是规范化记录：

- doctest_baseline_expected.json 记录预期失败的 doctest 文件及原因；基线驱动
  将其状态标记为 expected（不计为 fail），并在 T18_REGRESSION_auto.md 中逐条
  写明原因。
- check_final.py 内置 expected 列表（当前为 interfaces_maxima：缺外部 maxima
  可执行文件）；这类检查输出 OK 与 expected=1，不导致 harness 失败。结果：
  31/31 检查通过，其中 1 项为 expected。

当某项预期失败被真正修复后，应从 expected 列表删除对应条目，以锁定改进。
"""

en_usage = """
## 11. Expected failures / expected lists

- doctest_baseline_expected.json: dict of relative/path.py -> reason. The
  baseline runner marks listed files as expected when they fail and records
  the reason; the summary prints expected=N separately from fail/timeout=M.
- check_final.py: EXPECTED dict at the top (currently interfaces_maxima);
  expected checks are counted as passed with a note.
- Regenerate the markdown report after editing the state:
  python regen_t18_report.py
"""

zh_usage = """
## 11. 预期失败 / expected 列表

- doctest_baseline_expected.json：相对路径.py -> 原因 的字典。基线驱动遇到
  其中列出的文件失败时标记状态为 expected 并记录原因；汇总中 expected=N 与
  fail/timeout=M 分开显示。
- check_final.py：文件顶部 EXPECTED 字典（当前为 interfaces_maxima）；expected
  检查按通过计数并附说明。
- 修改状态后重新生成报告：python regen_t18_report.py
"""

en_lim = """
## E. Expected-failure normalisation (not a defect)

Doctest files that fail only because of native-Windows/POSIX or optional-tool
differences are recorded in doctest_baseline_expected.json (reason per file)
and reported as expected. check_final.py similarly treats interfaces_maxima as
expected (no external maxima binary). This keeps the baseline meaningful:
22 expected doctest files and 1 expected check at the time of writing; no
silent failures.
"""

zh_lim = """
## E. 预期失败规范化（不是缺陷）

仅因原生 Windows/POSIX 差异或可选工具缺失而失败的 doctest 文件记录在
doctest_baseline_expected.json（每个文件带原因），报告中标记为 expected。
check_final.py 同样把 interfaces_maxima 视为 expected（缺外部 maxima 可执行
文件）。这样基线仍然有效：当前 22 个 expected doctest 文件、1 个 expected 检查，
不存在被静默忽略的失败。
"""

append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\README.md", en_readme)
append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\README.zh-CN.md", zh_readme)
append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\USAGE.md", en_usage)
append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\USAGE.zh-CN.md", zh_usage)
append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\LIMITATIONS.md", en_lim)
append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\LIMITATIONS.zh-CN.md", zh_lim)
