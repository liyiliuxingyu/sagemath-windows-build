import ctypes, sys, os, ctypes.wintypes as wt
k32 = ctypes.WinDLL("kernel32")
ntdll = ctypes.WinDLL("ntdll")
psapi = ctypes.WinDLL("psapi")
k32.GetCurrentProcess.restype = wt.HANDLE
psapi.EnumProcessModules.argtypes = [wt.HANDLE, ctypes.POINTER(wt.HMODULE), wt.DWORD, ctypes.POINTER(wt.DWORD)]
psapi.EnumProcessModules.restype = wt.BOOL
psapi.GetModuleInformation.argtypes = [wt.HANDLE, wt.HMODULE, ctypes.c_void_p, wt.DWORD]
psapi.GetModuleInformation.restype = wt.BOOL
k32.GetModuleFileNameW.argtypes = [wt.HMODULE, wt.LPWSTR, wt.DWORD]
k32.GetModuleFileNameW.restype = wt.DWORD
ntdll.RtlCaptureStackBackTrace.argtypes = [wt.DWORD, wt.DWORD, ctypes.POINTER(ctypes.c_void_p), ctypes.POINTER(wt.DWORD)]
ntdll.RtlCaptureStackBackTrace.restype = wt.WORD

class MODULEINFO(ctypes.Structure):
    _fields_ = [("lpBaseOfDll", ctypes.c_void_p), ("SizeOfImage", wt.DWORD), ("EntryPoint", ctypes.c_void_p)]

def module_list():
    h = k32.GetCurrentProcess()
    arr = (wt.HMODULE * 4096)()
    needed = wt.DWORD()
    psapi.EnumProcessModules(h, arr, ctypes.sizeof(arr), ctypes.byref(needed))
    n = needed.value // ctypes.sizeof(wt.HMODULE)
    out = []
    buf = ctypes.create_unicode_buffer(1024)
    for i in range(n):
        info = MODULEINFO()
        if psapi.GetModuleInformation(h, arr[i], ctypes.byref(info), ctypes.sizeof(info)):
            k32.GetModuleFileNameW(arr[i], buf, 1024)
            out.append((int(info.lpBaseOfDll), int(info.SizeOfImage), buf.value))
    return out

mods = module_list()
print("modules captured:", len(mods), flush=True)

def resolve(addr):
    for base, size, name in mods:
        if base <= addr < base + size:
            return "%s+0x%x" % (os.path.basename(name), addr - base)
    return "0x%x" % addr

UCRT = ctypes.CDLL("ucrtbase")
HANDLER = ctypes.CFUNCTYPE(None, ctypes.c_wchar_p, ctypes.c_wchar_p,
                           ctypes.c_wchar_p, ctypes.c_uint, ctypes.c_void_p)
log = open(r"D:\sn\singular-port\t91_invalidparam_trace.log", "a", encoding="utf-8", buffering=1)
def handler(expression, function, file, line, pformatter):
    try:
        log.write("INVALID_PARAM expr=%r func=%r file=%r line=%r\n" % (expression, function, file, line))
        frames = (ctypes.c_void_p * 24)()
        n = ntdll.RtlCaptureStackBackTrace(0, 24, frames, None)
        for i in range(n):
            log.write("  #%d %s\n" % (i, resolve(int(frames[i] or 0))))
        log.flush()
    except BaseException as e:
        try:
            log.write("handler error: %r\n" % (e,))
        except BaseException:
            pass
    return None
h = HANDLER(handler)
UCRT._set_invalid_parameter_handler(h)
print("handler installed", flush=True)
try:
    import sage.libs.gap.libgap as g
    print("eval:", g.libgap.eval("1+1"), flush=True)
except BaseException:
    import traceback; traceback.print_exc()
print("DONE", flush=True)
