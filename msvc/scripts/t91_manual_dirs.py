import os, sys
print("GAP_PREFIX:", os.environ.get("GAP_PREFIX"))
print("GAP_RUNTIME_BIN:", os.environ.get("GAP_RUNTIME_BIN"))
dirs = [os.environ.get("GAP_PREFIX"), os.environ.get("GAP_RUNTIME_BIN"),
        r"D:\sn\winports\gap-msvc",
        r"D:\sn\sage-10.10\build\cp312\src\sage\libs\gap"]
hs = []
for d in dirs:
    if d and os.path.isdir(d):
        hs.append(os.add_dll_directory(d))
print("dirs registered:", len(hs), flush=True)
import sage.libs.gap.libgap
print("libgap ok", sage.libs.gap.libgap.libgap.eval("1+1"), flush=True)
