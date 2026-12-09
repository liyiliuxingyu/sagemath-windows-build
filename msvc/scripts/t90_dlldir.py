import os, sys
print("wrapper start", flush=True)
for d in [r"D:\sn\winports\gap-msvc", r"D:\sn\sage-10.10\build\cp312\src\sage\libs\gap"]:
    try:
        os.add_dll_directory(d)
        print("added", d, flush=True)
    except Exception as e:
        print("add failed", d, e, flush=True)
import sage.libs.gap.util
print("util ok", flush=True)
import sage.libs.gap.libgap
print("libgap ok", flush=True)
print("GAP test:", sage.libs.gap.libgap.libgap.eval("1+1"), flush=True)
