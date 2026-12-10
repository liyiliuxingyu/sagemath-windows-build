import os
root = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\libs\pari"
for f in os.listdir(root):
    if not f.endswith((".pxd", ".pyx")):
        continue
    p = os.path.join(root, f)
    t = open(p, encoding="utf-8", errors="replace").read()
    for i, line in enumerate(t.splitlines(), 1):
        if "ffinit" in line or "ffgen" in line:
            print(f, i, line.strip()[:160])
