import ctypes, faulthandler
faulthandler.enable()
k = ctypes.windll.kernel32
k.GetModuleHandleW.restype = ctypes.c_void_p
print("import util", flush=True)
import sage.libs.gap.util as u
print("util imported, cygwin=", k.GetModuleHandleW("cygwin1.dll"), flush=True)
print("call initialize()", flush=True)
try:
    u.initialize()
    print("initialize OK, cygwin=", k.GetModuleHandleW("cygwin1.dll"), flush=True)
except BaseException as e:
    print("initialize FAILED", type(e).__name__, e, flush=True)
print("DONE", flush=True)
