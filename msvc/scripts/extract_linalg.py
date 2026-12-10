import tarfile, os
d = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\linalg-src"
for name in ["givaro-4.2.0.tar.gz", "fflas-ffpack-2.5.0.tar.gz", "linbox-1.7.0.tar.gz"]:
    p = os.path.join(d, name)
    try:
        with tarfile.open(p, "r:gz") as t:
            t.extractall(d)
        print("extracted", name)
    except Exception as e:
        print("ERR", name, type(e).__name__, str(e)[:200])
print(os.listdir(d))
