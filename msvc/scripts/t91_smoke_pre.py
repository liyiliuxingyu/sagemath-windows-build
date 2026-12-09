import ctypes, os, sys, importlib
pre = sys.argv[1] if len(sys.argv) > 1 else ""
if pre:
    print("pre-import:", pre, flush=True)
    importlib.import_module(pre)
    print("pre-import ok", flush=True)
dll = r"D:\sn\winports\gap-msvc\libgap.dll"
k = ctypes.windll.kernel32
k.GetModuleHandleW.restype = ctypes.c_void_p
lib = ctypes.WinDLL(dll)
CB = ctypes.CFUNCTYPE(None)
mark = CB(lambda: None)
err = CB(lambda: print("GAP-ERROR-CALLBACK", flush=True))
lib.GAP_Initialize.argtypes = [ctypes.c_int, ctypes.POINTER(ctypes.c_char_p), CB, CB, ctypes.c_int]
lib.GAP_Initialize.restype = None
root = b"D:/sn/winports/gap/runtime/opt/gap-4.16.1"
gaprc = b"D:/sn/sage-10.10/src/sage/libs/gap/sage.gaprc"
args = [b"sage", b"-A", b"-l", root, b"-m", b"64m", b"-q", b"-E", b"--nointeract", b"-x", b"4096", gaprc]
argv = (ctypes.c_char_p * len(args))(*args)
print("cygwin before init:", k.GetModuleHandleW("cygwin1.dll"), flush=True)
lib.GAP_Initialize(len(args), argv, mark, err, 0)
print("GAP_INIT_OK", flush=True)
lib.GAP_EvalString.argtypes = [ctypes.c_char_p]
lib.GAP_EvalString.restype = ctypes.c_void_p
print("eval ok:", bool(lib.GAP_EvalString(b"1+2;")), flush=True)
print("DONE", flush=True)
