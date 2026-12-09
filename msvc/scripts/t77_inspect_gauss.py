import os, re, json
p = r"D:\sn\winports\gsrc\gap-4.16.1\pkg\gauss\src\gauss.c"
t = open(p, encoding="utf-8", errors="replace").read()
names = re.findall(r"GVAR_FUNC\(([^,]+)", t)
print("gauss functions:", names[:20])
print("--- head ---")
print(t[:1200])
