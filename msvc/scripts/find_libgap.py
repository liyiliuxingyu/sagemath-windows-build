import os
roots = [r"D:\sn\winports", r"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev", r"D:\sn\sage-10.10\build\cp312"]
for root in roots:
    for dirpath, dirs, files in os.walk(root):
        if "libgap.dll" in files:
            p = os.path.join(dirpath, "libgap.dll")
            print(p, os.path.getsize(p), os.path.getmtime(p))
