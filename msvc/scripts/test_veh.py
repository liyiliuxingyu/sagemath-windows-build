import ctypes, sys
from ctypes import wintypes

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

seen = set()
def describe(addr):
    if not addr:
        return "null"
    mbi = MEMORY_BASIC_INFORMATION()
    if kernel32.VirtualQuery(ctypes.c_void_p(addr), ctypes.byref(mbi), ctypes.sizeof(mbi)):
        base = mbi.AllocationBase
        buf = ctypes.create_unicode_buffer(1024)
        kernel32.GetModuleFileNameW(ctypes.c_void_p(base), buf, 1024)
        return "%s rva=0x%x" % (buf.value, addr - base)
    return "unknown"

count = [0]
def handler(ep):
    rec = ep.contents.ExceptionRecord.contents
    count[0] += 1
    if count[0] <= 6 or count[0] % 200 == 0:
        addr = rec.ExceptionAddress or 0
        print("VEH #%d code=0x%08x addr=%s module=%s" % (
            count[0], rec.ExceptionCode, hex(addr), describe(addr)), flush=True)
    return 0

CB = ctypes.WINFUNCTYPE(ctypes.c_long, ctypes.POINTER(EXCEPTION_POINTERS))
cb = CB(handler)
h = kernel32.AddVectoredExceptionHandler(1, cb)
print("handler installed", flush=True)
try:
    import sage.groups.matrix_gps.finitely_generated_gap as m
    print("IMPORT OK", flush=True)
except BaseException as e:
    print("IMPORT FAILED", type(e).__name__, e, flush=True)
print("exceptions seen:", count[0], flush=True)
