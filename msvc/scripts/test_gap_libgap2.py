import ctypes, os
g = r"C:\Program Files\GAP-4.16.1\runtime\opt\gap-4.16.1"
rt = r"C:\Program Files\GAP-4.16.1\runtime\bin"
os.environ["PATH"] = rt + ";" + os.path.join(g, "bin") + ";" + os.environ.get("PATH", "")
for d in (rt, os.path.join(g, "bin"), g):
    try:
        os.add_dll_directory(d)
    except OSError:
        pass
try:
    lib = ctypes.WinDLL(os.path.join(g, "libgap.dll"))
    print("libgap loaded OK")
except OSError as e:
    print("libgap FAIL:", e)
