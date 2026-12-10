import os, re
root = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage"
pat = re.compile(r"gf2e|m4rie")
hits = []
for dp, dn, fn in os.walk(root):
    for f in fn:
        if not f.endswith((".py", ".pyx", ".pxd", ".pyi")):
            continue
        p = os.path.join(dp, f)
        try:
            t = open(p, encoding="utf-8", errors="replace").read()
        except OSError:
            continue
        if "Matrix_gf2e_dense" in t or "matrix_gf2e_dense" in t:
            for i, line in enumerate(t.splitlines(), 1):
                if "gf2e" in line.lower() and ("import" in line or "MatrixSpace" in line or "m4rie" in line.lower() or "dense" in line.lower()):
                    hits.append((p.replace(root, "src/sage"), i, line.strip()[:140]))
for h in hits[:40]:
    print(h)
