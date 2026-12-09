import os, sys
os.add_dll_directory(r"D:\sn\winports\gap-msvc")
sys.path.insert(0, r"D:\sn\singular-port")
import t91_mod
print("import ok", flush=True)
t91_mod.run_gap()
print("init ok", flush=True)
