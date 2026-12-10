import json
rep = json.load(open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\conda_win64_current.json", encoding="utf-8"))
names = set()
for section in ("packages", "packages.conda"):
    for meta in rep.get(section, {}).values():
        names.add(meta["name"])
for t in ["maxima", "gap", "ecl", "libgap", "sbcl", "clisp", "gcl"]:
    found = sorted(n for n in names if t in n.lower())
    print("%-8s -> %s" % (t, found[:12]))
