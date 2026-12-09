import os, json
base = r"D:\sn\singular-port"
logs = os.path.join(base, "doctest_baseline_logs")
state = json.load(open(os.path.join(base, "doctest_baseline_state.json"), encoding="utf-8"))["runs"]
exp = json.load(open(os.path.join(base, "doctest_baseline_expected.json"), encoding="utf-8"))
want = ["sage/rings/infinity.py", "sage/matrix/args.pyx", "sage/matrix/constructor.pyx",
        "sage/rings/finite_rings/finite_field_constructor.py",
        "sage/rings/finite_rings/finite_field_ntl_gf2e.py",
        "sage/rings/finite_rings/integer_mod.pyx",
        "sage/rings/algebraic_closure_finite_field.py",
        "sage/rings/complex_arb.pyx",
        "sage/rings/finite_rings/residue_field.pyx"]
out = open(os.path.join(base, "survey_fail_details2.md"), "w", encoding="utf-8")
for rel, v in sorted(state.items(), key=lambda kv: kv[1]["rel"]):
    if v["rel"] not in want:
        continue
    out.write("\n## %s | %s | failures %s\n" % (v["rel"], v["status"], v["failures"]))
    txt = open(v["log"], encoding="utf-8", errors="replace").read()
    idx = 0
    count = 0
    while count < 2:
        i = txt.find("Failed example:", idx)
        if i < 0:
            break
        j = txt.find("******************************************************", i + 10)
        block = txt[i: j if j > 0 else i + 500]
        out.write("\n".join("    " + ln for ln in block.splitlines()[:14]) + "\n")
        idx = i + 10
        count += 1
out.close()
print("written")