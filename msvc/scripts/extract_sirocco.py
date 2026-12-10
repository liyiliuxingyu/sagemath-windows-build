import os
import tarfile

src = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\sirocco\libsirocco-2.1.1.tar.gz"
dst = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\sirocco\src"
os.makedirs(dst, exist_ok=True)
if not os.listdir(dst):
    with tarfile.open(src, "r:*") as tar:
        tar.extractall(dst, filter="data")
    print("extracted")
for root in [dst]:
    for dirpath, dirnames, filenames in os.walk(root):
        depth = dirpath[len(root):].count(os.sep)
        if depth <= 1:
            print(dirpath, "->", sorted(dirnames)[:10], sorted(filenames)[:10])
