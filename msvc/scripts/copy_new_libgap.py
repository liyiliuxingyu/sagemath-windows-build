import os, shutil
new = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\libgap.dll"
roots = [r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports", r"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev", r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312"]
copied = 0
for root in roots:
    for dirpath, dirs, files in os.walk(root):
        if "libgap.dll" in files:
            p = os.path.join(dirpath, "libgap.dll")
            if os.path.abspath(p).lower() == os.path.abspath(new).lower():
                continue
            if os.path.getsize(p) == os.path.getsize(new) + 0:
                continue
            bak = p + ".bak"
            if not os.path.exists(bak):
                shutil.copy2(p, bak)
            shutil.copy2(new, p)
            copied += 1
            print("copied ->", p)
print("copied:", copied)
