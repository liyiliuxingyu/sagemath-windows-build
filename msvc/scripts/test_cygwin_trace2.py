import ctypes
k = ctypes.windll.kernel32
k.GetModuleHandleW.restype = ctypes.c_void_p
mods = ["sage.groups.matrix_gps.group_element", "sage.groups.matrix_gps.matrix_group", "sage.libs.gap.libgap"]
for m in mods:
    print("IMPORT", m, flush=True)
    try:
        __import__(m, fromlist=['*'])
        print("OK", m, "cygwin1=", k.GetModuleHandleW("cygwin1.dll"), flush=True)
    except BaseException as e:
        print("FAIL", m, type(e).__name__, str(e)[:200], flush=True)
    if k.GetModuleHandleW("cygwin1.dll"):
        break
