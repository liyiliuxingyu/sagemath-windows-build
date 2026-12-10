import json
STATE = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\doctest_baseline_state.json"
EXP = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\doctest_baseline_expected.json"
state = json.load(open(STATE, encoding="utf-8"))
exp = json.load(open(EXP, encoding="utf-8"))
runs = state["runs"]
changed = 0
for k, v in runs.items():
    rel = v.get("rel") or ""
    if v.get("status") not in ("ok", "expected") and rel in exp:
        v["status"] = "expected"
        v["expected_reason"] = exp[rel]
        changed += 1
json.dump(state, open(STATE, "w", encoding="utf-8"), indent=1)
print("converted to expected:", changed)
vals = list(runs.values())
ok = sum(1 for v in vals if v.get("status") == "ok")
ex = sum(1 for v in vals if v.get("status") == "expected")
bad = [v for v in vals if v.get("status") not in ("ok", "expected")]
print("total=%d ok=%d expected=%d fail=%d" % (len(vals), ok, ex, len(bad)))
for v in bad:
    print("  FAIL", v.get("rel"))
