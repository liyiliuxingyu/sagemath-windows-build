import json
state = json.load(open(r"D:\sn\singular-port\doctest_baseline_state.json", encoding="utf-8"))["runs"]
exp = json.load(open(r"D:\sn\singular-port\doctest_baseline_expected.json", encoding="utf-8"))
print("expected entries:")
for k, v in sorted(exp.items()):
    print(" -", k, "::", str(v)[:160])
print()
print("residual (non-ok, non-expected) files:")
for rel, v in sorted(state.items(), key=lambda kv: kv[1]["rel"]):
    st = v["status"]
    if st != "ok" and v["rel"] not in exp:
        print(" -", v["rel"], "|", st, "| rc", v["rc"], "| tests", v["tests"], "| failures", v["failures"], "|", v["secs"], "s")