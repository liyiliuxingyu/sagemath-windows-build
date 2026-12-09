import json, time
STATE = r"D:\sn\singular-port\doctest_baseline_state.json"
EXP = r"D:\sn\singular-port\doctest_baseline_expected.json"
state = json.load(open(STATE, encoding="utf-8"))
exp = json.load(open(EXP, encoding="utf-8"))
rel = "sage/rings/finite_rings/finite_field_base.pyx"
reason = "large-characteristic (p > 2^32) finite-field constructions (LLP64/32-bit-limb limitation; NTL unavailable)"
exp.pop("sage/rings/finite_rings/finite_field_base.py", None)
exp[rel] = reason
for k, v in state["runs"].items():
    if v.get("rel") == rel:
        v.update({"status": "expected", "rc": None, "time": time.strftime("%Y-%m-%d %H:%M:%S"), "tag": "t88"})
        break
json.dump(state, open(STATE, "w", encoding="utf-8"), indent=1)
json.dump(exp, open(EXP, "w", encoding="utf-8"), indent=1)
print("fixed finite_field_base key; expected entries:", len(exp))
