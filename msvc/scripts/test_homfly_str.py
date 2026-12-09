import ctypes
import os
envroot = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev"
bin = os.path.join(envroot, "Library", "bin")
trefoil = b'1 6 0 1  1 -1  2 1  0 -1  1 1  2 -1 0 1 1 1 2 1'
gc = ctypes.CDLL(os.path.join(bin, "gc.dll"))
gc.GC_init()
hf = ctypes.CDLL(os.path.join(bin, "homfly.dll"))
hf.homfly_str.restype = ctypes.c_char_p
hf.homfly_str.argtypes = [ctypes.c_char_p]
print("call homfly_str:", flush=True)
out = hf.homfly_str(trefoil)
print("result:", out, flush=True)
