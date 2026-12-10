p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\conpty.py"
t = open(p, encoding="utf-8").read()
if "class PROCESS_INFORMATION" not in t:
    t = t.replace("_k32.CreateProcessW.argtypes = [", """class PROCESS_INFORMATION(ctypes.Structure):
    _fields_ = [
        ("hProcess", wt.HANDLE),
        ("hThread", wt.HANDLE),
        ("dwProcessId", wt.DWORD),
        ("dwThreadId", wt.DWORD),
    ]


_k32.CreateProcessW.argtypes = [""", 1)
    t = t.replace("ctypes.POINTER(wt.PROCESS_INFORMATION)]", "ctypes.POINTER(PROCESS_INFORMATION)]", 1)
    t = t.replace("pi = wt.PROCESS_INFORMATION()", "pi = PROCESS_INFORMATION()", 1)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("PROCESS_INFORMATION added")
else:
    print("already")
