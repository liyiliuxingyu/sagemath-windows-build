import ctypes, os
base = r"D:\sn\sage-10.10\build\cp312\src\sage\libs\gap"
print("loading util.pyd via ctypes", flush=True)
h = ctypes.WinDLL(os.path.join(base, "util.cp312-win_amd64.pyd"))
print("util.pyd loaded", h._handle, flush=True)
print("loading libgap.dll", flush=True)
h2 = ctypes.WinDLL(os.path.join(base, "libgap.dll"))
print("libgap.dll loaded", h2._handle, flush=True)
print("DONE", flush=True)
