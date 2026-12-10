import ctypes, os, sys, runpy
from ctypes import wintypes

kernel32 = ctypes.windll.kernel32

class MBI(ctypes.Structure):
    _fields_ = [("BaseAddress", ctypes.c_void_p), ("AllocationBase", ctypes.c_void_p),
                ("AllocationProtect", wintypes.DWORD), ("RegionSize", ctypes.c_size_t),
                ("State", wintypes.DWORD), ("Protect", wintypes.DWORD), ("Type", wintypes.DWORD)]

class ER(ctypes.Structure):
    pass
ER._fields_ = [("ExceptionCode", wintypes.DWORD), ("ExceptionFlags", wintypes.DWORD),
               ("ExceptionRecord", ctypes.POINTER(ER)), ("ExceptionAddress", ctypes.c_void_p),
               ("NumberParameters", wintypes.DWORD),
               ("ExceptionInformation", ctypes.c_ulonglong * 15)]
class EP(ctypes.Structure):
    _fields_ = [("ExceptionRecord", ctypes.POINTER(ER)), ("ContextRecord", ctypes.c_void_p)]

def describe(addr):
    if not addr:
        return "null"
    mbi = MBI()
    if kernel32.VirtualQuery(ctypes.c_void_p(addr), ctypes.byref(mbi), ctypes.sizeof(mbi)):
        base = mbi.AllocationBase
        buf = ctypes.create_unicode_buffer(1024)
        kernel32.GetModuleFileNameW(ctypes.c_void_p(base), buf, 1024)
        return "%s+0x%x" % (buf.value, addr - base)
    return "?"

seen = {"n": 0}
def handler(ep):
    rec = ep.contents.ExceptionRecord.contents
    code = rec.ExceptionCode
    if code in (0xc0000005, 0xc000000fd if False else 0xc0000409, 0xc0000028, 0xc00000fd):
        seen["n"] += 1
        if seen["n"] <= 40:
            print("VEH code=0x%08x addr=%s" % (code, describe(rec.ExceptionAddress or 0)), flush=True)
    return 0

CB = ctypes.WINFUNCTYPE(ctypes.c_long, ctypes.POINTER(EP))
cb = CB(handler)
kernel32.AddVectoredExceptionHandler(1, cb)
print("VEH installed", flush=True)

import faulthandler
faulthandler.enable()

os.chdir(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10")
sys.argv = ["sage.doctest", "--serial", "--warn-long", "5.0",
            "--random-seed", "12345",
            r"src\sage\groups\perm_gps\permgroup_element.pyx"]
print("argv:", sys.argv, flush=True)
runpy.run_module("sage.doctest", run_name="__main__")
