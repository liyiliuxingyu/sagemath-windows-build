import ctypes, os
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\m4ri-2.dll"
d = ctypes.CDLL(p)
d.mzd_init.restype = ctypes.c_void_p
d.mzd_init.argtypes = [ctypes.c_int, ctypes.c_int]
d.mzd_write_bit.restype = None
d.mzd_write_bit.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_int]
d.mzd_echelonize.restype = ctypes.c_int
d.mzd_echelonize.argtypes = [ctypes.c_void_p, ctypes.c_int]
d.mzd_mul.restype = ctypes.c_void_p
d.mzd_mul.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p]
A = d.mzd_init(3, 3)
B = d.mzd_init(3, 3)
d.mzd_write_bit(A, 0, 1, 1)
d.mzd_write_bit(A, 1, 0, 1)
d.mzd_write_bit(A, 2, 2, 1)
d.mzd_write_bit(B, 0, 0, 1)
d.mzd_write_bit(B, 1, 1, 1)
d.mzd_write_bit(B, 2, 2, 1)
print("init ok", A, B, flush=True)
r = d.mzd_echelonize(A, 1)
print("echelon rank:", r, flush=True)
C = d.mzd_mul(None, A, B)
print("mul ok", C, flush=True)
print("DONE", flush=True)
