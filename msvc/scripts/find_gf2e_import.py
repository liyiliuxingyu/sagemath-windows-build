import os
root = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage"
hits = []
for dp, dn, fn in os.walk(root):
    for f in fn:
        if not f.endswith((".py", ".pyx")):
            continue
        p = os.path.join(dp, f)
        if "matrix_gf2e" in f:
            continue
        try:
            t = open(p, encoding="utf-8", errors="replace").read()
        except OSError:
            continue
        if "matrix_gf2e_dense" in t:
            for i, line in enumerate(t.splitlines(), 1):
                if "matrix_gf2e_dense" in line:
                    hits.append((p.replace(root, "src/sage"), i, line.strip()[:150]))
for h in hits[:30]:
    print(h)
