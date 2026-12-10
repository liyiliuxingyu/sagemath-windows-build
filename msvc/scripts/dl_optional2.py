import os
import urllib.request

base = "https://mirrors.mit.edu/sage/spkg/upstream"
targets = [
    ("coxeter/coxeter-8ac9c71723c8ca57a836d6381aed125261e44e9e.tar.bz2", r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\coxeter3\coxeter-8ac9c.tar.bz2"),
    ("libbraiding/libbraiding-1.3.2-actually-1.3.2.tar.gz", r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\libbraiding\libbraiding-1.3.2.tar.gz"),
    ("sirocco/libsirocco-2.1.1.tar.gz", r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\sirocco\libsirocco-2.1.1.tar.gz"),
    ("mcqd/mcqd-1.0.tar.bz2", r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\mcqd\mcqd-1.0.tar.bz2"),
]
for rel, out in targets:
    os.makedirs(os.path.dirname(out), exist_ok=True)
    if os.path.exists(out) and os.path.getsize(out) > 1000:
        print("exists:", out, os.path.getsize(out))
        continue
    url = base + "/" + rel
    print("download", url)
    urllib.request.urlretrieve(url, out)
    print("saved", out, os.path.getsize(out))
