import json
s = json.load(open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\doctest_baseline_state.json"))
runs = list(s["runs"].values())
ok = [r for r in runs if r.get("status") == "ok"]
ex = [r for r in runs if r.get("status") == "expected"]
bad = [r for r in runs if r.get("status") not in ("ok", "expected")]
print("total", len(runs), "ok", len(ok), "expected", len(ex), "fail", len(bad))
for r in bad:
    print("FAIL", r.get("rel"), "tests=", r.get("tests"), "fails=", r.get("failures"))
