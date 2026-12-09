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
        return "%s base=0x%x rva=0x%x" % (buf.value.split(chr(92))[-1], base, addr - base)
    return "unknown"

state = {"n": 0}
def handler(ep):
    rec = ep.contents.ExceptionRecord.contents
    code = rec.ExceptionCode
    if code in (0xc0000005, 0xc00000fd, 0xc0000028, 0xc0000409):
        state["n"] += 1
        if state["n"] <= 20:
            print("VEH code=0x%08x %s" % (code, describe(rec.ExceptionAddress or 0)), flush=True)
    return 0

CB = ctypes.WINFUNCTYPE(ctypes.c_long, ctypes.POINTER(EXCEPTION_POINTERS))
cb = CB(handler)
kernel32.AddVectoredExceptionHandler(1, cb)
print("VEH installed", flush=True)
from sage.all import libgap
print("libgap ok", flush=True)
try:
    libgap.eval('PathSystemProgram("cmd.exe");')
    print("PathSystemProgram ok", flush=True)
except BaseException as e:
    print("PathSystemProgram raised:", e, flush=True)
try:
    libgap.eval('DirectoryCurrent();')
    print("DirectoryCurrent ok", flush=True)
except BaseException as e:
    print("DirectoryCurrent raised:", e, flush=True)
try:
    r = libgap.eval('Exec("echo hello");')
    print("Exec ok:", r, flush=True)
except BaseException as e:
    print("Exec raised:", type(e).__name__, str(e)[:200], flush=True)
print("DONE", flush=True)
