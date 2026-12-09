import ctypes
from ctypes import wintypes

kernel32 = ctypes.windll.kernel32
ntdll = ctypes.windll.ntdll

class MEMORY_BASIC_INFORMATION(ctypes.Structure):
    _fields_ = [("BaseAddress", ctypes.c_void_p),
                ("AllocationBase", ctypes.c_void_p),
                ("AllocationProtect", wintypes.DWORD),
                ("RegionSize", ctypes.c_size_t),
                ("State", wintypes.DWORD),
                ("Protect", wintypes.DWORD),
                ("Type", wintypes.DWORD)]

class UNICODE_STRING(ctypes.Structure):
    _fields_ = [("Length", wintypes.USHORT),
                ("MaximumLength", wintypes.USHORT),
                ("Buffer", ctypes.c_wchar_p)]

class LOADED(ctypes.Structure):
    _fields_ = [("Flags", wintypes.DWORD),
                ("FullDllName", UNICODE_STRING),
                ("BaseDllName", UNICODE_STRING),
                ("DllBase", ctypes.c_void_p),
                ("SizeOfImage", wintypes.DWORD)]

class _U(ctypes.Union):
    _fields_ = [("Loaded", LOADED)]

class DLL_NOTIFICATION_DATA(ctypes.Structure):
    _fields_ = [("u", _U)]

def describe(addr):
    mbi = MEMORY_BASIC_INFORMATION()
    if kernel32.VirtualQuery(ctypes.c_void_p(addr), ctypes.byref(mbi), ctypes.sizeof(mbi)):
        base = mbi.AllocationBase
        buf = ctypes.create_unicode_buffer(1024)
        kernel32.GetModuleFileNameW(ctypes.c_void_p(base), buf, 1024)
        return "%s+0x%x" % (buf.value.split("\\")[-1], addr - base)
    return hex(addr)

count = [0]
def cb(reason, data, ctx):
    if reason != 1:
        return
    name = data.contents.u.Loaded.BaseDllName.Buffer or ""
    low = name.lower()
    if "cygwin" in low or "gap" in low or "gmp" in low or "zlib" in low:
        count[0] += 1
        if count[0] <= 6:
            frames = (ctypes.c_void_p * 24)()
            n = kernel32.CaptureStackBackTrace(2, 24, frames, None)
            print("DLL LOAD:", name, "base=", hex(data.contents.u.Loaded.DllBase or 0), flush=True)
            for i in range(min(n, 10)):
                print("   frame %d: %s" % (i, describe(frames[i] or 0)), flush=True)

CB = ctypes.WINFUNCTYPE(None, wintypes.ULONG, ctypes.POINTER(DLL_NOTIFICATION_DATA), ctypes.c_void_p)
cbf = CB(cb)
cookie = ctypes.c_void_p()
ntdll.LdrRegisterDllNotification.argtypes = [wintypes.ULONG, CB, ctypes.c_void_p, ctypes.POINTER(ctypes.c_void_p)]
ntdll.LdrRegisterDllNotification.restype = ctypes.c_long
print("registered", ntdll.LdrRegisterDllNotification(0, cbf, None, ctypes.byref(cookie)), flush=True)
print("import sage.libs.gap.util", flush=True)
import sage.libs.gap.util as u
print("imported, dll events:", count[0], flush=True)
