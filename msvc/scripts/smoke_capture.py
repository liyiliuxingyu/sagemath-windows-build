import ctypes
dll = r"D:\sn\winports\gap-msvc\libgap.dll"
lib = ctypes.WinDLL(dll)
CB = ctypes.CFUNCTYPE(None)
errs = []
err = CB(lambda: (errs.append(1), print("GAP-ERROR-CALLBACK", flush=True)))
arch = ctypes.POINTER(ctypes.c_void_p)
lib.GAP_Initialize.argtypes = [ctypes.c_int, ctypes.POINTER(ctypes.c_char_p), CB, CB, ctypes.c_int]
lib.GAP_Initialize.restype = None
root = b"D:/sn/winports/gap/runtime/opt/gap-4.16.1"
args = [b"sage", b"-A", b"-l", root, b"-m", b"64m", b"-q", b"-E", b"--nointeract", b"-x", b"4096"]
argv = (ctypes.c_char_p * len(args))(*args)
lib.GAP_Initialize(len(args), argv, CB(lambda: None), err, 0)
print("init ok", flush=True)
lib.GAP_ValueGlobalVariable.argtypes = [ctypes.c_char_p]
lib.GAP_ValueGlobalVariable.restype = ctypes.c_void_p
lib.NEW_STRING.argtypes = [ctypes.c_long]
lib.NEW_STRING.restype = ctypes.c_void_p
lib.GAP_IsList.argtypes = [ctypes.c_void_p]
lib.GAP_IsList.restype = ctypes.c_int
lib.GAP_IsString.argtypes = [ctypes.c_void_p]
lib.GAP_IsString.restype = ctypes.c_int
lib.GAP_CallFunc2Args.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p]
lib.GAP_CallFunc2Args.restype = ctypes.c_void_p
s = lib.NEW_STRING(0)
print("s=", hex(s) if s else s, "IsList=", lib.GAP_IsList(s), "IsString=", lib.GAP_IsString(s), flush=True)
ots = lib.GAP_ValueGlobalVariable(b"OutputTextString")
print("OutputTextString=", hex(ots) if ots else ots, flush=True)
gtrue = ctypes.c_void_p.in_dll(lib, "GAP_True").value
print("GAP_True=", hex(gtrue) if gtrue else gtrue, flush=True)
st = lib.GAP_CallFunc2Args(ots, s, gtrue)
print("stream=", hex(st) if st else st, "errors=", len(errs), flush=True)
print("DONE", flush=True)
