import ctypes, os
g = r"C:\Program Files\GAP-4.16.1\runtime\opt\gap-4.16.1"
dll = os.path.join(g, "libgap.dll")
print("libgap exists:", os.path.exists(dll))
os.add_dll_directory(os.path.join(g, "bin"))
os.add_dll_directory(os.path.dirname(dll))
try:
    lib = ctypes.WinDLL(dll)
    print("libgap.dll loaded OK")
    for name in ("GAP_Initialize", "GAP_EvalString", "GAP_NewPermanentObject"):
        try:
            fn = getattr(lib, name)
            print("export:", name, "OK")
        except AttributeError:
            print("export missing:", name)
except OSError as e:
    print("libgap load FAIL:", e)
