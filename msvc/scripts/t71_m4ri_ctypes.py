import ctypes, os
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\m4ri-2.dll"
print("exists", os.path.exists(p))
try:
    d = ctypes.CDLL(p)
    print("loaded")
except Exception as e:
    print("load ERR", e); raise SystemExit
for name in ["mzd_init", "mzd_free", "mzd_rank", "mzd_echelonize", "mzd_copy", "mzd_det"]:
    try:
        getattr(d, name); print("EXPORT", name)
    except Exception:
        print("noexport", name)
try:
    mzd_init = d.mzd_init; mzd_init.restype = ctypes.c_void_p
    mzd_init.argtypes = [ctypes.c_int, ctypes.c_int]
    m = mzd_init(2, 2)
    print("mzd_init ok", m)
    if m:
        try:
            rank = d.mzd_rank; rank.restype = ctypes.c_int; rank.argtypes = [ctypes.c_void_p]
            print("rank:", rank(m))
        except Exception as e:
            print("rank ERR", e)
except Exception as e:
    print("mzd ERR", type(e).__name__, e)
