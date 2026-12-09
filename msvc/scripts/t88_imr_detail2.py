import re
p = r"D:\sn\singular-port\t88_dt_imr2.log"
txt = open(p, encoding="utf-8", errors="replace").read()
blocks = re.findall(r"Failed example:.*?(?=Failed example:|\*\*\*\*\*\*|\Z)", txt, re.S)
print(blocks[0][-1800:])
