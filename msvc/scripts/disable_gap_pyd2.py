import os, shutil
srcdir = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\src\sage\libs\gap"
backup = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap_built_pyd\sage\libs\gap"
os.makedirs(backup, exist_ok=True)
moved = []
for fn in os.listdir(srcdir):
    if fn.endswith(".pyd"):
        shutil.move(os.path.join(srcdir, fn), os.path.join(backup, fn))
        moved.append(fn)
print("moved", moved)
left = [f for f in os.listdir(srcdir) if f.endswith(".pyd")]
print("left:", left)
