p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\check_final.py"
t = open(p, encoding="utf-8").read()
marker = "import os, subprocess, sys, json, time\nTIMEOUT"
if marker in t and "_free_memory_gb" not in t:
    guard = '''import os, subprocess, sys, json, time

def _free_memory_gb():
    try:
        import ctypes
        class MEMORYSTATUSEX(ctypes.Structure):
            _fields_ = [("dwLength", ctypes.c_ulong),
                        ("dwMemoryLoad", ctypes.c_ulong),
                        ("ullTotalPhys", ctypes.c_ulonglong),
                        ("ullAvailPhys", ctypes.c_ulonglong),
                        ("ullTotalPageFile", ctypes.c_ulonglong),
                        ("ullAvailPageFile", ctypes.c_ulonglong),
                        ("ullTotalVirtual", ctypes.c_ulonglong),
                        ("ullAvailVirtual", ctypes.c_ulonglong),
                        ("ullAvailExtendedVirtual", ctypes.c_ulonglong)]
        ms = MEMORYSTATUSEX()
        ms.dwLength = ctypes.sizeof(MEMORYSTATUSEX)
        ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(ms))
        return ms.ullAvailPhys / (1024.0 ** 3)
    except Exception:
        return None

_free = _free_memory_gb()
if _free is not None:
    print("free physical memory: %.2f GB" % _free, flush=True)
    if _free < 0.5:
        print("WARNING: less than 0.5 GB free; Sage imports may be very slow and some checks may crash.", flush=True)

TIMEOUT'''
    t = t.replace(marker, guard, 1)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("memory guard added")
else:
    print("marker missing or already present")
