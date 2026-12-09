import os, re
p = r"D:\sn\singular-port\t81_verify3_sageinspect.log"
txt = open(p, encoding="utf-8", errors="replace").read()
fails = re.findall(r"Failed example:.*?(?=Failed example:|\*\*\*\*\*\*|\Z)", txt, re.S)
print("failures:", len(fails))
for blk in fails:
    print(blk[:700])
