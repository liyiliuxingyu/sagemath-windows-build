import ctypes
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\m4ri-2.dll"
d = ctypes.CDLL(p)
for name in ["mzd_row","mzd_row_const","mzd_init","mzd_echelonize","mzd_echelonize_m4ri","mzd_echelonize_naive","mzed_mul","mzd_mul","m4ri_init","m4ri_mm_malloc"]:
    try:
        getattr(d, name); print("EXPORT", name)
    except Exception:
        print("MISSING", name)
