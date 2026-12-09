import os, re
p = r"D:\sn\singular-port\doctest_baseline_logs\sage__matrix__matrix0.pyx.log"
txt = open(p, encoding="utf-8", errors="replace").read()
blocks = re.findall(r"Failed example:.*?(?=Failed example:|\*\*\*\*\*\*|\Z)", txt, re.S)
print("blocks:", len(blocks))
for b in blocks[:5]:
    print(b[:500])
