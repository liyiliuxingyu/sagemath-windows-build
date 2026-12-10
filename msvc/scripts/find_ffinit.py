import os, re
root = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage"
pats = re.compile(r"ffinit|FF_Flxq|t_FFELT|ffelt_init|FFELT")
hits = []
for dp, dn, fn in os.walk(root):
    for f in fn:
        if not f.endswith((".py", ".pyx", ".pxd", ".pxi", ".c")):
            continue
        p = os.path.join(dp, f)
        try:
            t = open(p, encoding="utf-8", errors="replace").read()
        except OSError:
            continue
        if "ffinit" in t or "FFELT" in t:
            for i, line in enumerate(t.splitlines(), 1):
                if "ffinit" in line or "FFELT" in line:
                    hits.append((p.replace(root, "src/sage"), i, line.strip()[:140]))
for h in hits[:40]:
    print(h)
