import ctypes, os, sys
dll = r"D:\sn\winports\gap-msvc\libgap.dll"
cb = r"D:\sn\singular-port\t91_cb.dll"
os.add_dll_directory(r"D:\sn\winports\gap-msvc")
lib = ctypes.WinDLL(dll)
cblib = ctypes.WinDLL(cb)
mark = ctypes.cast(cblib.noop_mark, ctypes.c_void_p)
err = ctypes.cast(cblib.noop_err, ctypes.c_void_p)
lib.GAP_Initialize.argtypes = [ctypes.c_int, ctypes.POINTER(ctypes.c_char_p),
                               ctypes.c_void_p, ctypes.c_void_p, ctypes.c_int]
lib.GAP_Initialize.restype = None
root = b"D:/sn/winports/gap/runtime/opt/gap-4.16.1"
gaprc = b"D:/sn/sage-10.10/src/sage/libs/gap/sage.gaprc"
args = [b"sage", b"-A", b"-l", root, b"-m", b"64m", b"-q", b"-E",
        b"--nointeract", b"-x", b"4096", gaprc]
argv = (ctypes.c_char_p * len(args))(*args)
print("calling with C noop callbacks", flush=True)
lib.GAP_Initialize(len(args), argv, mark, err, 0)
print("GAP_INIT_OK", flush=True)
lib.GAP_EvalString.argtypes = [ctypes.c_char_p]
lib.GAP_EvalString.restype = ctypes.c_void_p
print("eval:", lib.GAP_EvalString(b"1+2;"), flush=True)
print("DONE", flush=True)
