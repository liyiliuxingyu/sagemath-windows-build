import os, re
L = r"D:\sn\singular-port\doctest_baseline_logs"
for name in ["sage__misc__package_dir.py", "sage__misc__bindable_class.py", "sage__structure__dynamic_class.py", "sage__misc__edit_module.py", "sage__misc__persist.pyx"]:
    p = os.path.join(L, name + ".log")
    print("="*15, name)
    if not os.path.exists(p):
        print("NO LOG"); continue
    txt = open(p, encoding="utf-8", errors="replace").read()
    m = re.search(r"Failed example:.*?(?=\*\*\*\*|$)", txt, re.S)
    print(m.group(0)[:1200] if m else "no failure found")
