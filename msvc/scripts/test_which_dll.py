import ctypes
from sage.all import libgap
k = ctypes.windll.kernel32
k.GetModuleHandleW.restype = ctypes.c_void_p
h = k.GetModuleHandleW("libgap.dll")
buf = ctypes.create_unicode_buffer(1024)
k.GetModuleFileNameW(ctypes.c_void_p(h), buf, 1024)
print("loaded libgap.dll:", buf.value, flush=True)
print("libgap.eval test:", flush=True)
try:
    print(libgap.eval("1/0;"))
except BaseException as e:
    print("raised:", e)
print("DONE", flush=True)
