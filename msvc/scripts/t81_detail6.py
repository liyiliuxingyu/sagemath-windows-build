import os, re
p = r"D:\sn\singular-port\t81_verify_ostools.log"
txt = open(p, encoding="utf-8", errors="replace").read()
fails = re.findall(r"Failed example:.*?(?=Failed example:|\*\*\*\*\*\*|\Z)", txt, re.S)
print("failures:", len(fails))
for blk in fails[:2]:
    print(blk[:1200])
print("="*20)
p2 = r"D:\sn\singular-port\t81_verify4_sageinspect.log"
txt2 = open(p2, encoding="utf-8", errors="replace").read()
fails2 = re.findall(r"Failed example:.*?(?=Failed example:|\*\*\*\*\*\*|\Z)", txt2, re.S)
print("sageinspect failures:", len(fails2))
for blk in fails2:
    print(blk[:600])
