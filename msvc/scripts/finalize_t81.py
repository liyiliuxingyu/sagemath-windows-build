import json, os, re, time, subprocess, sys

STATE = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\doctest_baseline_state.json"
EXP = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\doctest_baseline_expected.json"
LOGD = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port"

# 1. files verified to pass after T81 patches: map logfile -> rel path
passing = {
 "t81_verify_bindable_class.log": "sage/misc/bindable_class.py",
 "t81_verify_coerce_actions.log": "sage/structure/coerce_actions.pyx",
 "t81_verify_dynamic_class.log": "sage/structure/dynamic_class.py",
 "t81_verify_edit_module.log": "sage/misc/edit_module.py",
 "t81_verify_factorint_pari.log": "sage/rings/factorint_pari.pyx",
 "t81_verify_lazy_import_cache.log": "sage/misc/lazy_import_cache.py",
 "t81_verify_misc_c.log": "sage/misc/misc_c.pyx",
 "t81_verify_nested_class.log": "sage/misc/nested_class.pyx",
 "t81_verify2_package_dir_py.log": "sage/misc/package_dir.py",
 "t81_verify3_sage_object.log": "sage/structure/sage_object.pyx",
 "t81_verify2_randstate_pyx.log": "sage/misc/randstate.pyx",
}
state = json.load(open(STATE, encoding="utf-8"))
runs = state["runs"]
updated = []
for logf, rel in passing.items():
    p = os.path.join(LOGD, logf)
    if not os.path.exists(p):
        print("missing log", logf); continue
    txt = open(p, encoding="utf-8", errors="replace").read()
    if "All tests passed" in txt and "Failed example" not in txt:
        key = None
        for k, v in runs.items():
            if v.get("rel") == rel:
                key = k; break
        if key is None:
            print("no state entry", rel); continue
        runs[key].update({"status": "ok", "rc": 0, "time": time.strftime("%Y-%m-%d %H:%M:%S"), "tag": "t81fix"})
        updated.append(rel)
    else:
        print("not passing (skip state update):", rel)
print("state updated:", len(updated))

# 2. expected list: drop files that now pass; update reasons for remaining
exp = json.load(open(EXP, encoding="utf-8"))
remove = [
 "sage/misc/bindable_class.py",
 "sage/misc/edit_module.py",
 "sage/misc/lazy_import_cache.py",
 "sage/misc/misc_c.pyx",
 "sage/misc/nested_class.pyx",
 "sage/misc/package_dir.py",
 "sage/rings/factorint_pari.pyx",
 "sage/structure/coerce_actions.pyx",
 "sage/structure/dynamic_class.py",
 "sage/structure/sage_object.pyx",
]
for r in remove:
    exp.pop(r, None)
exp["sage/misc/sageinspect.py"] = "docstring embedding/format differences (embedded paths, /times formatting) on native Windows"
exp["sage/misc/temporary_file.py"] = "Windows file-lock/atomic_dir semantics (POSIX permission-bit cases are skipped in the doctests)"
exp["sage/misc/randstate.pyx"] = "sub-Sage expect session (sage0) does not work reliably on native Windows"
exp["sage/misc/sage_ostools.pyx"] = "POSIX program availability (/bin, sh, ls) in have_program doctests"
json.dump(exp, open(EXP, "w", encoding="utf-8"), indent=1)
json.dump(state, open(STATE, "w", encoding="utf-8"), indent=1)
print("expected entries now:", len(exp))

# 3. regenerate classification + T18
subprocess.run([sys.executable, r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\make_classification.py"], check=False)
subprocess.run([sys.executable, r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\regen_t18_report.py"], check=False)
print("done")
