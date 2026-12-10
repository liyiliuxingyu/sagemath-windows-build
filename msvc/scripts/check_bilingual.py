import os, glob
root = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port"
mds = sorted(os.path.basename(p) for p in glob.glob(os.path.join(root, "*.md")))
pairs = []
missing = []
for m in mds:
    if m.endswith(".zh-CN.md"):
        continue
    base = m[:-3]
    zh = base + ".zh-CN.md"
    if zh in mds:
        pairs.append((m, zh))
    else:
        missing.append(m)
print("pairs:", len(pairs))
print("missing zh:", missing)
# check index mentions
idx = open(os.path.join(root, "BILINGUAL_INDEX.md"), encoding="utf-8").read()
not_indexed = [m for m in mds if m not in idx and not m.endswith(".zh-CN.md")]
print("not in index:", not_indexed)
