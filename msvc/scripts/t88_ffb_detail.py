import os, re
p = r"D:\sn\singular-port\t88_dt_ffb.log"
txt = open(p, encoding="utf-8", errors="replace").read()
blocks = re.findall(r"Failed example:.*?(?=Failed example:|\*\*\*\*\*\*|\Z)", txt, re.S)
print("ffb failures:", len(blocks))
for b in blocks[:6]:
    print(b[:600])
