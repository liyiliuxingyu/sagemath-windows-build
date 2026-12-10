import os
import tarfile

src = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\maxima\maxima-5.49.0.tar.gz"
dst = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\maxima\src"
os.makedirs(dst, exist_ok=True)
if not os.listdir(dst):
    with tarfile.open(src, "r:*") as tar:
        tar.extractall(dst, filter="data")
    print("extracted")
for name in sorted(os.listdir(dst))[:5]:
    print("top:", name)
