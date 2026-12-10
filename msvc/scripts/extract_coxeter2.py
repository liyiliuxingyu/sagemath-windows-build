import os
import tarfile

src = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\coxeter3\coxeter-8ac9c.tar.bz2"
dst = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\coxeter3\src2"
os.makedirs(dst, exist_ok=True)
if not os.listdir(dst):
    with tarfile.open(src, "r:*") as tar:
        tar.extractall(dst, filter="data")
    print("extracted")
for name in sorted(os.listdir(dst)):
    print("top:", name)
