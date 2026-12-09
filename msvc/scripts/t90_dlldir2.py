import os, sys, faulthandler
faulthandler.enable()
print("wrapper start", flush=True)
h1 = os.add_dll_directory(r"D:\sn\winports\gap-msvc")
h2 = os.add_dll_directory(r"D:\sn\sage-10.10\build\cp312\src\sage\libs\gap")
print("added both", flush=True)
import sage.libs.gap.libgap as g
print("libgap ok", g.eval("1+1"), flush=True)
