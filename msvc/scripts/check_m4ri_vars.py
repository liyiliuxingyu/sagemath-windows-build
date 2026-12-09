import ctypes
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\m4ri-2.dll"
d = ctypes.CDLL(p)
for name in ["m4ri_codebook", "m4ri_mmc_cache", "m4ri_init", "mzd_init", "mzed_init"]:
    try:
        getattr(d, name); print("EXPORT", name)
    except Exception:
        print("MISSING", name)
