import os, re
L = r"D:\sn\singular-port\doctest_baseline_logs"
for name in ["sage__misc__sageinspect.py", "sage__misc__nested_class.pyx", "sage__structure__sage_object.pyx"]:
    p = os.path.join(L, name + ".log")
    print("="*20, name, os.path.exists(p))
    if not os.path.exists(p): continue
    txt = open(p, encoding="utf-8", errors="replace").read()
    m = re.search(r"Failed example:.*?(?=\*\*\*\*|$)", txt, re.S)
    if m:
        print(m.group(0)[:2000])
