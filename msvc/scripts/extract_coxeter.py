import os
import tarfile

src = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\coxeter3\coxeter3-1.1.spkg"
dst = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\coxeter3\src"
os.makedirs(dst, exist_ok=True)
if tarfile.is_tarfile(src):
    with tarfile.open(src, "r:*") as tar:
        tar.extractall(dst, filter="data")
    print("extracted")
else:
    print("not a tar file")
for root, dirs, files in os.walk(dst):
    depth = root[len(dst):].count(os.sep)
    if depth <= 2:
        print(root, "dirs=", len(dirs), "files=", len(files))
