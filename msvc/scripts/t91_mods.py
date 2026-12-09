import os, sys, ctypes, ctypes.wintypes as wt
os.add_dll_directory(r"D:\sn\winports\gap-msvc")
psapi = ctypes.WinDLL("psapi")
k32 = ctypes.WinDLL("kernel32")
k32.GetCurrentProcess.restype = wt.HANDLE
psapi.EnumProcessModules.argtypes = [wt.HANDLE, ctypes.POINTER(wt.HMODULE), wt.DWORD, ctypes.POINTER(wt.DWORD)]
psapi.EnumProcessModules.restype = wt.BOOL
k32.GetModuleFileNameW.argtypes = [wt.HMODULE, wt.LPWSTR, wt.DWORD]
k32.GetModuleFileNameW.restype = wt.DWORD

def list_modules():
    h = k32.GetCurrentProcess()
    arr = (wt.HMODULE * 8192)()
    needed = wt.DWORD()
    if not psapi.EnumProcessModules(h, arr, ctypes.sizeof(arr), ctypes.byref(needed)):
        raise ctypes.WinError()
    n = needed.value // ctypes.sizeof(wt.HMODULE)
    out = []
    buf = ctypes.create_unicode_buffer(1024)
    for i in range(n):
        k32.GetModuleFileNameW(arr[i], buf, 1024)
        out.append(buf.value)
    return out

mode = sys.argv[1]
u = None
if mode in ("util", "util_cmin5"):
    import sage.libs.gap.util as u
elif mode == "libgap":
    import sage.libs.gap.libgap as lg
    print("libgap module imported", flush=True)

mods = [m for m in list_modules() if any(k in m.lower() for k in ("libgap", "libgmp", "zlib"))]
print("loaded:", flush=True)
for m in mods:
    print("  " + m, flush=True)
print("total modules:", len(list_modules()), flush=True)

if mode.startswith("util_cmin5"):
    sys.path.insert(0, r"D:\sn\singular-port")
    mark, err = [int(x) for x in u.callback_addresses()]
    import t91_cmin5
    argv = ["sage", "-A", "-l", u.kernel_info()[2], "-m", "64m", "-q", "-E",
            "--nointeract", "-x", "4096",
            r"D:\sn\sage-10.10\src\sage\libs\gap\sage.gaprc"]
    print("calling cmin5.run...", flush=True)
    t91_cmin5.run(argv, mark, err)
    print("cmin5 init ok", flush=True)
    print("eval:", t91_cmin5.eval_string("1+1;"), flush=True)
print("DONE", flush=True)
