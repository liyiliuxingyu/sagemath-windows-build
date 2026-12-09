import os, sys, ctypes
mode = sys.argv[1]
if mode == "element":
    import sage.libs.gap.element
    print("element imported", flush=True)
elif mode == "util":
    import sage.libs.gap.util
    print("util imported", flush=True)
elif mode == "none":
    print("no sage gap import", flush=True)
libpath = r"D:\sn\sage-10.10\build\cp312\src\sage\libs\gap\libgap.dll"
lib = ctypes.CDLL(libpath)
lib.GAP_Initialize.argtypes = [ctypes.c_int, ctypes.POINTER(ctypes.c_char_p), ctypes.c_void_p, ctypes.c_void_p, ctypes.c_int]
lib.GAP_Initialize.restype = None
args = [b"sage", b"-A", b"-l", b"D:/sn/winports/gap/runtime/opt/gap-4.16.1",
        b"-m", b"64m", b"-q", b"-E", b"--nointeract", b"-x", b"4096",
        b"D:/sn/sage-10.10/src/sage/libs/gap/sage.gaprc"]
argv = (ctypes.c_char_p * len(args))(*args)
cb = ctypes.CFUNCTYPE(None)(lambda: None)
print("calling ctypes GAP_Initialize;", flush=True)
lib.GAP_Initialize(len(args), argv, cb, cb, 0)
print("GAP init ok", flush=True)
