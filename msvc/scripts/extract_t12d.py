import os
import tarfile

srcs = [
    (r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\mcqd\mcqd-1.0.tar.bz2", r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\mcqd\src"),
    (r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\libbraiding\libbraiding-1.3.2.tar.gz", r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\libbraiding\src"),
]
for src, dst in srcs:
    if not os.path.exists(src):
        print("missing", src)
        continue
    os.makedirs(dst, exist_ok=True)
    if not os.listdir(dst):
        with tarfile.open(src, "r:*") as tar:
            tar.extractall(dst, filter="data")
        print("extracted", src)
    else:
        print("already", dst)
for root in (r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\mcqd\src", r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\libbraiding\src"):
    for name in sorted(os.listdir(root))[:20]:
        print(root, "->", name)
