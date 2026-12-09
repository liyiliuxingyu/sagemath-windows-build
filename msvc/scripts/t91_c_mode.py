import os, ctypes
os.add_dll_directory(r"D:\sn\winports\gap-msvc")
import sys
mode = sys.argv[1] if len(sys.argv) > 1 else "none"
if mode == "cysignals":
    import cysignals
    print("cysignals imported", flush=True)
elif mode == "sageall":
    from sage.all import *
    print("sage.all imported", flush=True)
elif mode == "sagestruct":
    import sage.structure.element
    print("sage.structure.element imported", flush=True)
d = ctypes.WinDLL(r"D:\sn\singular-port\t91_test_gapinit2.dll")
print("init:", d.run_gap(), flush=True)
print("eval:", d.eval_gap(), flush=True)
print("DONE", flush=True)
