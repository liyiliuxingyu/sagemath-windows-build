import os
import tarfile
import urllib.request

os.makedirs(r"D:\sn\winports\pkgs\rubiks", exist_ok=True)
out = r"D:\sn\winports\pkgs\rubiks\rubiks-20070912.tar.bz2"
if not os.path.exists(out) or os.path.getsize(out) < 1000:
    urllib.request.urlretrieve("https://mirrors.mit.edu/sage/spkg/upstream/rubiks/rubiks-20070912.tar.bz2", out)
    print("downloaded", os.path.getsize(out))
dst = r"D:\sn\winports\pkgs\rubiks\src"
os.makedirs(dst, exist_ok=True)
if not os.listdir(dst):
    with tarfile.open(out, "r:*") as tar:
        tar.extractall(dst, filter="data")
    print("extracted")
for dirpath, dirnames, filenames in os.walk(dst):
    depth = dirpath[len(dst):].count(os.sep)
    if depth <= 2:
        print(dirpath, "->", sorted(filenames)[:12])
