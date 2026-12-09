import os
paths = [
    r"D:\sn\winports\pkgs\coxeter3\coxeter-8ac9c.tar.bz2",
    r"D:\sn\winports\pkgs\libbraiding\libbraiding-1.3.2.tar.gz",
    r"D:\sn\winports\pkgs\sirocco\libsirocco-2.1.1.tar.gz",
    r"D:\sn\winports\pkgs\mcqd\mcqd-1.0.tar.bz2",
]
for p in paths:
    print(os.path.exists(p), os.path.getsize(p) if os.path.exists(p) else 0, p)
