import os, re
L = r"D:\sn\singular-port\doctest_baseline_logs"
for name in ["sage__misc__sage_ostools.pyx", "sage__misc__citation.pyx", "sage__misc__misc_c.pyx", "sage__structure__factorization.py", "sage__structure__parent.pyx"]:
    p = os.path.join(L, name + ".log")
    print("="*15, name)
    if not os.path.exists(p):
        print("NO LOG"); continue
    txt = open(p, encoding="utf-8", errors="replace").read()
    m = re.search(r"Failed example:.*?(?=\*\*\*\*|$)", txt, re.S)
    print(m.group(0)[:1000] if m else "none")
