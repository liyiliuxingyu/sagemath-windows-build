import json
rep = json.load(open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\conda_win64_current.json", encoding="utf-8"))
names = set()
for section in ("packages", "packages.conda"):
    for meta in rep.get(section, {}).values():
        names.add(meta["name"])
for t in ["7zip", "p7zip", "innoextract", "7-zip", "nsis"]:
    print(t, "->", sorted(n for n in names if t in n.lower())[:8])
