import ctypes, faulthandler
from ctypes import wintypes
faulthandler.enable()
kernel32 = ctypes.windll.kernel32
class MBI(ctypes.Structure):
    _fields_ = [("BaseAddress", ctypes.c_void_p), ("AllocationBase", ctypes.c_void_p),
                ("AllocationProtect", wintypes.DWORD), ("RegionSize", ctypes.c_size_t),
                ("State", wintypes.DWORD), ("Protect", wintypes.DWORD), ("Type", wintypes.DWORD)]
class ER(ctypes.Structure):
    pass
ER._fields_ = [("ExceptionCode", wintypes.DWORD), ("ExceptionFlags", wintypes.DWORD),
               ("ExceptionRecord", ctypes.POINTER(ER)), ("ExceptionAddress", ctypes.c_void_p),
               ("NumberParameters", wintypes.DWORD), ("ExceptionInformation", ctypes.c_ulonglong * 15)]
class EP(ctypes.Structure):
    _fields_ = [("ExceptionRecord", ctypes.POINTER(ER)), ("ContextRecord", ctypes.c_void_p)]
def describe(addr):
    try:
        if not addr: return "null"
        mbi = MBI()
        if kernel32.VirtualQuery(ctypes.c_void_p(addr), ctypes.byref(mbi), ctypes.sizeof(mbi)):
            buf = ctypes.create_unicode_buffer(1024)
            kernel32.GetModuleFileNameW(ctypes.c_void_p(mbi.AllocationBase), buf, 1024)
            return "%s+0x%x" % (buf.value.split(chr(92))[-1], addr - mbi.AllocationBase)
    except Exception as e:
        return "describe-err:%s" % e
    return "?"
cnt = {"n": 0}
def handler(ep):
    try:
        rec = ep.contents.ExceptionRecord.contents
        code = rec.ExceptionCode
        cnt["n"] += 1
        if cnt["n"] <= 60:
            print("VEH #%d code=0x%08x addr=%s" % (cnt["n"], code, describe(rec.ExceptionAddress or 0)), flush=True)
    except Exception as e:
        print("VEH handler err", e, flush=True)
    return 0
CB = ctypes.WINFUNCTYPE(ctypes.c_long, ctypes.POINTER(EP))
cb = CB(handler)
kernel32.AddVectoredExceptionHandler(1, cb)
print("VEH installed", flush=True)
from sage.all import libgap
print("libgap ok", flush=True)
try:
    r = libgap.eval("PGU(8,2)")
    print("PGU ok:", r, flush=True)
except BaseException as e:
    print("PGU raised:", type(e).__name__, str(e)[:300], flush=True)
print("DONE", flush=True)
