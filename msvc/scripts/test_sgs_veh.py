import ctypes, faulthandler
from ctypes import wintypes
faulthandler.enable()
kernel32 = ctypes.windll.kernel32

class MEMORY_BASIC_INFORMATION(ctypes.Structure):
    _fields_ = [("BaseAddress", ctypes.c_void_p),
                ("AllocationBase", ctypes.c_void_p),
                ("AllocationProtect", wintypes.DWORD),
                ("RegionSize", ctypes.c_size_t),
                ("State", wintypes.DWORD),
                ("Protect", wintypes.DWORD),
                ("Type", wintypes.DWORD)]

class EXCEPTION_RECORD(ctypes.Structure):
    pass
EXCEPTION_RECORD._fields_ = [
    ("ExceptionCode", wintypes.DWORD),
    ("ExceptionFlags", wintypes.DWORD),
    ("ExceptionRecord", ctypes.POINTER(EXCEPTION_RECORD)),
    ("ExceptionAddress", ctypes.c_void_p),
    ("NumberParameters", wintypes.DWORD),
    ("ExceptionInformation", ctypes.c_ulonglong * 15),
]
class EXCEPTION_POINTERS(ctypes.Structure):
    _fields_ = [("ExceptionRecord", ctypes.POINTER(EXCEPTION_RECORD)),
                ("ContextRecord", ctypes.c_void_p)]

def describe(addr):
    if not addr:
        return "null"
    mbi = MEMORY_BASIC_INFORMATION()
    if kernel32.VirtualQuery(ctypes.c_void_p(addr), ctypes.byref(mbi), ctypes.sizeof(mbi)):
        base = mbi.AllocationBase
        buf = ctypes.create_unicode_buffer(1024)
        kernel32.GetModuleFileNameW(ctypes.c_void_p(base), buf, 1024)
        return "%s base=%x rva=0x%x" % (buf.value, base, addr - base)
    return "unknown"

count = [0]
def handler(ep):
    rec = ep.contents.ExceptionRecord.contents
    count[0] += 1
    code = rec.ExceptionCode
    if code in (0xc0000005, 0xc00000fd, 0xc0000028, 0xc0000409):
        print("VEH #%d code=0x%08x addr=%s" % (count[0], code, describe(rec.ExceptionAddress or 0)), flush=True)
    elif count[0] <= 3:
        print("VEH #%d code=0x%08x (ignored)" % (count[0], code), flush=True)
    return 0

CB = ctypes.WINFUNCTYPE(ctypes.c_long, ctypes.POINTER(EXCEPTION_POINTERS))
cb = CB(handler)
h = kernel32.AddVectoredExceptionHandler(1, cb)
print("VEH installed", flush=True)
from sage.all import SymmetricGroup
G = SymmetricGroup(3)
print("group ok", flush=True)
sgs = G.strong_generating_system(implementation="gap")
print("SGS:", sgs, flush=True)
print("DONE", flush=True)
