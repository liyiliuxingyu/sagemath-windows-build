import os, shutil
root = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\src"
backup = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap_built_pyd"
moved = []
for rel in [
    "sage/libs/gap",
    "sage/groups",
    "sage/groups/matrix_gps",
    "sage/matrix",
]:
    srcdir = os.path.join(root, rel)
    if not os.path.isdir(srcdir):
        continue
    for fn in os.listdir(srcdir):
        if fn.endswith(".pyd") and ("libgap" in fn or "gap" in fn or rel == "sage/libs/gap"):
            if "libgap" in fn or "gap" in fn:
                dst = os.path.join(backup, rel)
                os.makedirs(dst, exist_ok=True)
                shutil.move(os.path.join(srcdir, fn), os.path.join(dst, fn))
                moved.append(rel + "/" + fn)
print("moved", len(moved))
for m in moved:
    print(m)
