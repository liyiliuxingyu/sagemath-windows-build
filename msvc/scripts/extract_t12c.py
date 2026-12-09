import os
import tarfile

for src, dst in [
    (r"D:\sn\winports\pkgs\lcalc\lcalc-2.1.0.tar.xz", r"D:\sn\winports\pkgs\lcalc\src"),
    (r"D:\sn\winports\pkgs\ecm\ecm-7.0.7.tar.gz", r"D:\sn\winports\pkgs\ecm\src"),
]:
    os.makedirs(dst, exist_ok=True)
    if not os.listdir(dst):
        with tarfile.open(src, "r:*") as tar:
            tar.extractall(dst, filter="data")
        print("extracted", src)
    else:
        print("already", dst)
for root in (r"D:\sn\winports\pkgs\lcalc\src", r"D:\sn\winports\pkgs\ecm\src"):
    for name in sorted(os.listdir(root)):
        print(root, "->", name)
