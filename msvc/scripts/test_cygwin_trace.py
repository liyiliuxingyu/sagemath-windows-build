import ctypes, faulthandler, sys
faulthandler.enable()
k = ctypes.windll.kernel32
k.GetModuleHandleW.restype = ctypes.c_void_p
steps = [
 "sage.combinat.integer_vector",
 "sage.groups.matrix_gps.finitely_generated",
 "sage.groups.matrix_gps.matrix_group_gap",
 "sage.matrix.matrix_space",
 "sage.misc.functional",
 "sage.modules.free_module_element",
 "sage.rings.fraction_field",
 "sage.rings.integer_ring",
 "sage.rings.polynomial.multi_polynomial_sequence",
 "sage.rings.polynomial.polynomial_ring_constructor",
 "sage.rings.power_series_ring",
]
for m in steps:
    print("IMPORT", m, flush=True)
    try:
        __import__(m, fromlist=['*'])
        print("OK", m, "cygwin1=", k.GetModuleHandleW("cygwin1.dll"), flush=True)
    except BaseException as e:
        print("FAIL", m, type(e).__name__, str(e)[:200], flush=True)
    h = k.GetModuleHandleW("cygwin1.dll")
    if h:
        print("cygwin1.dll LOADED after", m, flush=True)
        break
print("DONE", flush=True)
