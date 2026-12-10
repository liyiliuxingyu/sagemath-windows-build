import shutil
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\runtime\opt\gap-4.16.1\lib\type.g"
bak = p + ".orig"
shutil.copy(p, bak)
lines = open(p, encoding="utf-8", errors="replace").read().split(chr(10))
# insert debug prints before lines 336..348 (1-based)
for ln in range(336, 349):
    idx = ln - 1
    if idx < len(lines):
        lines.insert(idx, 'Print("#DBG-REACH-', random_suffix := str(ln), chr(10), ');')
# after inserts indices shift; easier: rebuild with markers keyed by original numbers processed descending
lines = open(bak, encoding="utf-8", errors="replace").read().split(chr(10))
for ln in range(348, 335, -1):
    idx = ln - 1
    lines.insert(idx, 'Print("#DBG-REACH-' + str(ln) + chr(92) + 'n");')
open(p, "w", encoding="utf-8", newline=chr(10)).write(chr(10).join(lines))
print("type.g debug prints inserted")
