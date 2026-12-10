import os, glob
src = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage"
build = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\src\sage"
pyx = [p for p in glob.glob(os.path.join(src, "**", "*.pyx"), recursive=True)]
pyd = set()
for p in glob.glob(os.path.join(build, "**", "*.pyd"), recursive=True):
    rel = os.path.relpath(p, build)
    rel = rel.replace(".cp312-win_amd64.pyd", ".pyx")
    pyd.add(os.path.normcase(rel))
missing = []
for p in pyx:
    rel = os.path.relpath(p, src)
    if os.path.normcase(rel) not in pyd:
        missing.append(rel)
print("pyx total:", len(pyx))
print("pyd total:", len(glob.glob(os.path.join(build, "**", "*.pyd"), recursive=True)))
print("unbuilt:", len(missing))
for m in missing:
    print("  ", m)
