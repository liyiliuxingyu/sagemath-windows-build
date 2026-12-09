import os, ctypes
os.add_dll_directory(r"D:\sn\winports\gap-msvc")
d = ctypes.WinDLL(r"D:\sn\singular-port\t91_test_gapinit.dll")
print("init:", d.run_gap(), flush=True)
print("eval:", d.eval_gap(), flush=True)
print("DONE", flush=True)
