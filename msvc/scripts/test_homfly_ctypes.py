import ctypes
import os
envroot = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev"
bin = os.path.join(envroot, "Library", "bin")
trefoil = b'1 6 0 1  1 -1  2 1  0 -1  1 1  2 -1 0 1 1 1 2 1'

print("step1: load gc", flush=True)
gc = ctypes.CDLL(os.path.join(bin, "gc.dll"))
print("gc loaded", flush=True)
try:
    gc.GC_init()
    print("GC_init called", flush=True)
except Exception as e:
    print("GC_init failed:", e, flush=True)

print("step2: load homfly", flush=True)
hf = ctypes.CDLL(os.path.join(bin, "homfly.dll"))
print("homfly loaded", flush=True)
hf.homfly.restype = ctypes.c_void_p
hf.homfly.argtypes = [ctypes.c_char_p]
print("step3: call homfly", flush=True)
ptr = hf.homfly(trefoil)
print("ptr:", ptr, flush=True)
