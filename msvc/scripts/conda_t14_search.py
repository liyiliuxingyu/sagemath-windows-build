import json
rep = json.load(open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\conda_win64_current.json", encoding="utf-8"))
names = set()
for section in ("packages", "packages.conda"):
    for meta in rep.get(section, {}).values():
        names.add(meta["name"])
targets = ["ffmpeg", "imagemagick", "texinfo", "jmol", "khoca", "rubiks", "kenzo",
           "graph_genus", "phitigra", "dot2tex", "graphviz", "snappy", "regina",
           "sloane", "cubic_hecke", "latte", "normaliz", "jupyter"]
for t in targets:
    found = sorted(n for n in names if t in n.lower())
    print("%-14s -> %s" % (t, found[:8]))
