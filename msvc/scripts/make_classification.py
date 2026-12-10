import json, os, time
S = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\doctest_baseline_state.json"
OUT = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\T59_DOCTEST_CLASSIFICATION.md"
s = json.load(open(S, encoding="utf-8"))
runs = sorted(s["runs"].values(), key=lambda r: r.get("rel", ""))
ok = [r for r in runs if r.get("status") == "ok"]
exp = [r for r in runs if r.get("status") == "expected"]
bad = [r for r in runs if r.get("status") not in ("ok", "expected")]

def cat(r):
    rc = r.get("rc")
    st = r.get("status")
    if st == "timeout" or rc == "TIMEOUT":
        return "timeout"
    if rc == 3221226505:
        return "crash-stack"
    if rc == 3221225477:
        return "crash-av"
    if rc == 3:
        return "aborted"
    return "test-fail"

from collections import Counter
c = Counter(cat(r) for r in bad)

lines = []
lines.append("# T59 doctest baseline classification")
lines.append("")
lines.append("English original. Chinese translation: [T59_DOCTEST_CLASSIFICATION.zh-CN.md](T59_DOCTEST_CLASSIFICATION.zh-CN.md).")
lines.append("")
lines.append("Generated: " + time.strftime("%Y-%m-%d %H:%M:%S"))
lines.append("")
lines.append("## Summary")
lines.append("")
lines.append("| status | count |")
lines.append("|---|---|")
lines.append("| ok | %d |" % len(ok))
lines.append("| expected (documented environment/optional-library reasons) | %d |" % len(exp))
lines.append("| crash (0xC0000409 stack) | %d |" % c.get("crash-stack", 0))
lines.append("| crash (0xC0000005 access violation) | %d |" % c.get("crash-av", 0))
lines.append("| timeout (900 s) | %d |" % c.get("timeout", 0))
lines.append("| aborted (rc=3, partial output) | %d |" % c.get("aborted", 0))
lines.append("| test failures (numeric/format differences) | %d |" % c.get("test-fail", 0))
lines.append("| **total** | **%d** |" % len(runs))
lines.append("")
lines.append("## Failure categories")
lines.append("")
lines.append("1. **expected** - files whose doctests need POSIX-only modules, absent")
lines.append("   optional libraries (givaro, maxima, ...) or pre-existing known")
lines.append("   differences; reasons are in doctest_baseline_expected.json.")
lines.append("2. **crash-stack (0xC0000409)** - deep recursion/stack overflow observed")
lines.append("   in the function-field / drinfeld-module test files; residual defect")
lines.append("   to investigate (not masked as expected).")
lines.append("3. **crash-av (0xC0000005)** - access violations in some PARI finite-field")
lines.append("   test files; residual defect.")
lines.append("4. **timeout** - doctest exceeded 900 s on this machine (heavy symbolic")
lines.append("   computations); rerun with a larger timeout when needed.")
lines.append("5. **aborted (rc=3)** - process exited before printing a summary")
lines.append("   (complex_double/mpc/mpfr, drinfeld_module ...).")
lines.append("6. **test-fail** - small numeric/format differences (PARI precision,")
lines.append("   hash values, finite-field order checks) - residual compatibility")
lines.append("   differences.")
lines.append("")
lines.append("## Files")
lines.append("")
lines.append("| file | status | category | rc | tests | failures |")
lines.append("|---|---|---|---|---|---|")
for r in runs:
    if r.get("status") == "ok":
        continue
    lines.append("| %s | %s | %s | %s | %s | %s |" % (
        r.get("rel"), r.get("status"), cat(r) if r.get("status") not in ("ok", "expected") else "expected",
        r.get("rc"), r.get("tests"), r.get("failures")))
lines.append("")
open(OUT, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
print("wrote", OUT)
print("counts:", dict(c), "ok", len(ok), "expected", len(exp), "total", len(runs))
