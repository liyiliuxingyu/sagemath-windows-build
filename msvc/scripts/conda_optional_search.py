import json
rep = json.load(open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\conda_win64_current.json", encoding="utf-8"))
names = set()
for section in ("packages", "packages.conda"):
    for meta in rep.get(section, {}).values():
        names.add(meta["name"])
targets = ["plantri", "buckygen", "benzene", "csdp", "flatter", "brial", "lrcalc",
           "givaro", "fflas", "linbox", "coxeter3", "libbraiding", "braiding",
           "homfly", "libhomfly", "lcalc", "ecm", "libecm", "sirocco", "mcqd",
           "rankwidth", "kenzo", "khoca", "normaliz", "cdd", "4ti2", "lrs",
           "palp", "topcom", "gfan", "latte", "msolve", "tdlib", "cryptominisat",
           "pycosat", "pplpy", "symmetrica"]
for t in targets:
    found = sorted(n for n in names if t in n.lower())
    if found:
        print("%-14s -> %s" % (t, found[:8]))
