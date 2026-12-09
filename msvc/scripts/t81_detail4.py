import os, re
L = r"D:\sn\singular-port\doctest_baseline_logs"
for name in ["sage__misc__misc_c.pyx", "sage__misc__sage_ostools.pyx"]:
    p = os.path.join(L, name + ".log")
    txt = open(p, encoding="utf-8", errors="replace").read()
    print("="*15, name)
    m = re.search(r"Failed example:.*?(?=Failed example:|\Z)", txt, re.S)
    print(m.group(0)[:3000] if m else "none")
