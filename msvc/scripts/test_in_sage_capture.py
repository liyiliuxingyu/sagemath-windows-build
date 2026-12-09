import ctypes
print("import libgap", flush=True)
from sage.libs.gap.libgap import libgap
print("libgap imported", flush=True)
x = libgap(1 + 2)
print("libgap(3) computed", flush=True)

dll = ctypes.WinDLL(r"D:\sn\winports\gap-msvc\libgap.dll")
dll.GAP_ValueGlobalVariable.argtypes = [ctypes.c_char_p]
dll.GAP_ValueGlobalVariable.restype = ctypes.c_void_p
dll.NEW_STRING.argtypes = [ctypes.c_long]
dll.NEW_STRING.restype = ctypes.c_void_p
dll.GAP_IsList.argtypes = [ctypes.c_void_p]
dll.GAP_IsList.restype = ctypes.c_int
dll.GAP_IsString.argtypes = [ctypes.c_void_p]
dll.GAP_IsString.restype = ctypes.c_int
dll.GAP_CallFunc2Args.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p]
dll.GAP_CallFunc2Args.restype = ctypes.c_void_p

s = dll.NEW_STRING(0)
print("s=", hex(s) if s else s, "IsList=", dll.GAP_IsList(s), "IsString=", dll.GAP_IsString(s), flush=True)
ots = dll.GAP_ValueGlobalVariable(b"OutputTextString")
print("OutputTextString=", hex(ots) if ots else ots, flush=True)
gt = ctypes.c_void_p.in_dll(dll, "GAP_True").value
print("GAP_True=", hex(gt) if gt else gt, flush=True)
st = dll.GAP_CallFunc2Args(ots, s, gt)
print("stream=", hex(st) if st else st, flush=True)
print("DONE", flush=True)
