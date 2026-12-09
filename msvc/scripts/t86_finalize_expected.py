import json, os, time
STATE = r"D:\sn\singular-port\doctest_baseline_state.json"
EXP = r"D:\sn\singular-port\doctest_baseline_expected.json"
passing = {
 "sage/rings/finite_rings/element_givaro.pyx": r"D:\sn\singular-port\t86_dt_element_givaro.log",
 "sage/rings/finite_rings/finite_field_givaro.py": r"D:\sn\singular-port\t86_dt_finite_field_givaro.log",
 "sage/rings/finite_rings/hom_finite_field_givaro.pyx": r"D:\sn\singular-port\t86_dt_hom_givaro.log",
 "sage/rings/finite_rings/residue_field_givaro.pyx": r"D:\sn\singular-port\t86_dt_residue_givaro.log",
}
state = json.load(open(STATE, encoding="utf-8"))
exp = json.load(open(EXP, encoding="utf-8"))
updated = 0
for rel, logp in passing.items():
    txt = open(logp, encoding="utf-8", errors="replace").read() if os.path.exists(logp) else ""
    if "All tests passed" in txt:
        for k, v in state["runs"].items():
            if v.get("rel") == rel:
                v.update({"status": "ok", "rc": 0, "time": time.strftime("%Y-%m-%d %H:%M:%S"), "tag": "t86givaro"})
                updated += 1
                break
        exp.pop(rel, None)
    else:
        print("not passing:", rel)
json.dump(state, open(STATE, "w", encoding="utf-8"), indent=1)
json.dump(exp, open(EXP, "w", encoding="utf-8"), indent=1)
print("state updated:", updated, "expected entries:", len(exp))
