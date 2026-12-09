import os
import shutil

src = r"D:\sn\winports\pkgs\ecm\src\ecm-7.0.7"
dst = r"D:\sn\winports\build\ecm"
if os.path.isdir(dst):
    shutil.rmtree(dst)
os.makedirs(dst)
for name in os.listdir(src):
    s = os.path.join(src, name)
    d = os.path.join(dst, name)
    if os.path.isdir(s):
        if name in ("tests", "m4"):
            continue
        shutil.copytree(s, d)
    else:
        shutil.copy2(s, d)
print("copied ecm tree to", dst)
print("entries:", len(os.listdir(dst)))
