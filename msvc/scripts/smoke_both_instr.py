import ctypes, os, sys
os.add_dll_directory(r"D:\sn\winports\gap-msvc")
lib = ctypes.WinDLL(r"D:\sn\winports\gap-msvc\libgap.dll")
CB = ctypes.CFUNCTYPE(None)
def mark_fn():
    sys.stderr.write("MARK_CB\n"); sys.stderr.flush()
def err_fn():
    sys.stderr.write("ERR_CB\n"); sys.stderr.flush()
Pmark = CB(mark_fn)
Perr = CB(err_fn)
lib.GAP_Initialize.argtypes = [ctypes.c_int, ctypes.POINTER(ctypes.c_char_p),
                               ctypes.c_void_p, ctypes.c_void_p, ctypes.c_int]
lib.GAP_Initialize.restype = None
root = b"D:/sn/winports/gap/runtime/opt/gap-4.16.1"
gaprc = b"D:/sn/sage-10.10/src/sage/libs/gap/sage.gaprc"
args = [b"sage", b"-A", b"-l", root, b"-m", b"64m", b"-q", b"-E",
        b"--nointeract", b"-x", b"4096", gaprc]
argv = (ctypes.c_char_p * len(args))(*args)
print("calling both-python callbacks (instrumented)", flush=True)
lib.GAP_Initialize(len(args), argv, Pmark, Perr, 0)
print("GAP_INIT_OK", flush=True)
