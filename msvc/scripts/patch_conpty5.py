p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\conpty.py"
t = open(p, encoding="utf-8").read()
old = "ctypes.cast(hpcon, ctypes.c_void_p), ctypes.sizeof(HPCON),"
new = "ctypes.byref(hpcon), ctypes.sizeof(HPCON),"
if old in t:
    t = t.replace(old, new, 1)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("UpdateProcThreadAttribute value fixed")
else:
    print("pattern not found")
