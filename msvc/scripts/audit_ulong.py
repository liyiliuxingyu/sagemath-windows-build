import os
root = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage"
hits = []
for dp, dn, fn in os.walk(root):
    for f in fn:
        if not f.endswith((".pyx", ".pxd", ".py")):
            continue
        p = os.path.join(dp, f)
        try:
            t = open(p, encoding="utf-8", errors="replace").read()
        except OSError:
            continue
        if "ulong" in t or "unsigned long" in t:
            for i, line in enumerate(t.splitlines(), 1):
                if ("ulong" in line or "unsigned long" in line) and ("cdef" in line or "=" in line):
                    hits.append((p.replace(root, "src/sage"), i, line.strip()[:150]))
for h in hits[:60]:
    print(h)
print("total:", len(hits))
