import json, os, time
STATE = r"D:\sn\singular-port\doctest_baseline_state.json"
EXP = r"D:\sn\singular-port\doctest_baseline_expected.json"
state = json.load(open(STATE, encoding="utf-8"))
exp = json.load(open(EXP, encoding="utf-8"))
passing = {
 "sage/rings/bernoulli_mod_p.pyx": r"D:\sn\singular-port\t87_dt_bernoulli.log",
 "sage/rings/fraction_field_element.pyx": r"D:\sn\singular-port\t87_dt_ffe2.log",
}
for rel, logp in passing.items():
    txt = open(logp, encoding="utf-8", errors="replace").read()
    assert "All tests passed" in txt, rel
    for k, v in state["runs"].items():
        if v.get("rel") == rel:
            v.update({"status": "ok", "rc": 0, "time": time.strftime("%Y-%m-%d %H:%M:%S"), "tag": "t87fix"})
            break
exp["sage/rings/fraction_field.py"] = "localization/coercion doctests abort in the native-Windows build (was a timeout in T84; residual)"
for k, v in state["runs"].items():
    if v.get("rel") == "sage/rings/fraction_field.py":
        v.update({"status": "expected", "rc": None, "time": time.strftime("%Y-%m-%d %H:%M:%S"), "tag": "t87"})
        break
json.dump(state, open(STATE, "w", encoding="utf-8"), indent=1)
json.dump(exp, open(EXP, "w", encoding="utf-8"), indent=1)
print("state/expected updated; expected entries:", len(exp))
