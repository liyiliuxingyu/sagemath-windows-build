import json
rep = json.load(open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\conda_win64_current.json", encoding="utf-8"))
names = set()
for section in ("packages", "packages.conda"):
    for meta in rep.get(section, {}).values():
        names.add(meta["name"])
for cand in ("gc", "libgc", "bdw-gc", "bdw_gc"):
    print(cand, "->", sorted(n for n in names if cand in n.lower())[:10])
for n in sorted(names):
    if n in ("gc", "libgc"):
        print("exact:", n)
