import json, os, time
STATE = r"D:\sn\singular-port\doctest_baseline_state.json"
EXP = r"D:\sn\singular-port\doctest_baseline_expected.json"
state = json.load(open(STATE, encoding="utf-8"))
exp = json.load(open(EXP, encoding="utf-8"))
ok_files = {
 "sage/rings/finite_rings/element_base.pyx": r"D:\sn\singular-port\t88_dt_eb.log",
 "sage/rings/finite_rings/integer_mod_ring.py": r"D:\sn\singular-port\t88_dt_imr3.log",
}
# 7 already-ok drinfeld/function_field files were recorded by the t88 regression run
for rel, logp in ok_files.items():
    txt = open(logp, encoding="utf-8", errors="replace").read()
    assert "All tests passed" in txt, rel
    for k, v in state["runs"].items():
        if v.get("rel") == rel:
            v.update({"status": "ok", "rc": 0, "time": time.strftime("%Y-%m-%d %H:%M:%S"), "tag": "t88fix"})
            break
# finite_field_base: 3 clean failures from the documented large-characteristic limit
exp["sage/rings/finite_rings/finite_field_base.py"] = "large-characteristic (p > 2^32) finite-field constructions (LLP64/32-bit-limb limitation; NTL unavailable)"
for k, v in state["runs"].items():
    if v.get("rel") == "sage/rings/finite_rings/finite_field_base.py":
        v.update({"status": "expected", "rc": None, "time": time.strftime("%Y-%m-%d %H:%M:%S"), "tag": "t88"})
        break
json.dump(state, open(STATE, "w", encoding="utf-8"), indent=1)
json.dump(exp, open(EXP, "w", encoding="utf-8"), indent=1)
print("state/expected updated; expected entries:", len(exp))
