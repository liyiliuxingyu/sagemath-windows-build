import os, glob, json
src = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage"
build = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\src\sage"
pyx = sorted(glob.glob(os.path.join(src, "**", "*.pyx"), recursive=True))
pyd = set()
for p in glob.glob(os.path.join(build, "**", "*.pyd"), recursive=True):
    rel = os.path.relpath(p, build).replace(".cp312-win_amd64.pyd", ".pyx")
    pyd.add(os.path.normcase(rel))
missing = [os.path.relpath(p, src) for p in pyx if os.path.normcase(os.path.relpath(p, src)) not in pyd]
print("pyx:", len(pyx), "pyd:", len(glob.glob(os.path.join(build, "**", "*.pyd"), recursive=True)), "unbuilt:", len(missing))
for m in missing:
    print(" ", m)
# features absent grouped
info = json.load(open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\capability_matrix.json"))
absent = sorted(set(info["absent"]))
print("features:", info["count"], "present:", len(set(info["present"])), "absent:", len(absent))
print("ABSENT:", ", ".join(absent))
