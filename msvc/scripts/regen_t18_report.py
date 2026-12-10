import json, time
STATE = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\doctest_baseline_state.json"
EXP = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\doctest_baseline_expected.json"
REPORT = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\T18_REGRESSION_auto.md"
state = json.load(open(STATE, encoding="utf-8"))
exp = json.load(open(EXP, encoding="utf-8"))
runs = sorted(state["runs"].values(), key=lambda r: r.get("rel", ""))
with open(REPORT, "w", encoding="utf-8") as fh:
    fh.write("# Automated doctest baseline (resumable)\n\n")
    fh.write("Generated: %s\n\n" % time.strftime("%Y-%m-%d %H:%M:%S"))
    fh.write("State: doctest_baseline_state.json; expected-failure list: doctest_baseline_expected.json\n\n")
    ok = [r for r in runs if r.get("status") == "ok"]
    ex = [r for r in runs if r.get("status") == "expected"]
    bad = [r for r in runs if r.get("status") not in ("ok", "expected")]
    fh.write("Summary: %d runs, %d ok, %d expected, %d failed.\n\n" % (len(runs), len(ok), len(ex), len(bad)))
    fh.write("## Expected failures (Windows/optional limitations)\n\n")
    fh.write("| file | reason |\n|---|---|\n")
    for r in ex:
        fh.write("| %s | %s |\n" % (r.get("rel"), r.get("expected_reason", exp.get(r.get("rel"), ""))))
    fh.write("\n## Failures requiring triage\n\n")
    if bad:
        fh.write("| file | status | rc | tests | failures |\n|---|---|---|---|---|\n")
        for r in bad:
            fh.write("| %s | %s | %s | %s | %s |\n" % (r.get("rel"), r.get("status"), r.get("rc"), r.get("tests"), r.get("failures")))
    else:
        fh.write("None.\n")
    fh.write("\n## All runs\n\n| file | status | tests | failures | secs |\n|---|---|---|---|---|\n")
    for r in runs:
        fh.write("| %s | %s | %s | %s | %s |\n" % (r.get("rel"), r.get("status"), r.get("tests"), r.get("failures"), r.get("secs")))
print("report regenerated; runs:", len(runs), "ok:", len(ok), "expected:", len(ex), "fail:", len(bad))
