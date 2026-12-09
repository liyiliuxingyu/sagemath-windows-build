import os, re
L = r"D:\sn\singular-port\doctest_baseline_logs"
for name in ["sage__misc__persist.pyx", "sage__misc__randstate.pyx"]:
    p = os.path.join(L, name + ".log")
    txt = open(p, encoding="utf-8", errors="replace").read()
    print("="*15, name)
    m = re.findall(r"Failed example:.*?(?=Failed example:|\*\*\*\*\*\*|\Z)", txt, re.S)
    print("failures:", len(m))
    for blk in m[:2]:
        print(blk[:800])
