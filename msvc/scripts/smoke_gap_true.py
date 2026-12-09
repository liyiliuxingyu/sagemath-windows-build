import ctypes
dll = r"D:\sn\winports\gap-msvc\libgap.dll"
lib = ctypes.WinDLL(dll)
CB = ctypes.CFUNCTYPE(None)
lib.GAP_Initialize.argtypes = [ctypes.c_int, ctypes.POINTER(ctypes.c_char_p), CB, CB, ctypes.c_int]
lib.GAP_Initialize.restype = None
root = b"D:/sn/winports/gap/runtime/opt/gap-4.16.1"
args = [b"sage", b"-A", b"-l", root, b"-m", b"64m", b"-q", b"-E", b"--nointeract", b"-x", b"4096"]
argv = (ctypes.c_char_p * len(args))(*args)
lib.GAP_Initialize(len(args), argv, CB(lambda: None), CB(lambda: None), 0)
for n in ["GAP_True", "GAP_False", "GAP_Fail"]:
    v = ctypes.c_void_p.in_dll(lib, n).value
    print(n, "=", hex(v) if v else v, flush=True)
# check NEW_STRING + OutputTextString via GAP_ValueGlobalVariable & CallFunc2Args
lib.GAP_ValueGlobalVariable.argtypes = [ctypes.c_char_p]
lib.GAP_ValueGlobalVariable.restype = ctypes.c_void_p
ots = lib.GAP_ValueGlobalVariable(b"OutputTextString")
print("OutputTextString =", hex(ots) if ots else ots, flush=True)
print("DONE", flush=True)
