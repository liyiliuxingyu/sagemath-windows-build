p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\conpty.py"
t = open(p, encoding="utf-8").read()
if "class STARTUPINFOW" not in t:
    t = t.replace("""class STARTUPINFOEXW(ctypes.Structure):""", """class STARTUPINFOW(ctypes.Structure):
    _fields_ = [
        ("cb", wt.DWORD),
        ("lpReserved", wt.LPWSTR),
        ("lpDesktop", wt.LPWSTR),
        ("lpTitle", wt.LPWSTR),
        ("dwX", wt.DWORD),
        ("dwY", wt.DWORD),
        ("dwXSize", wt.DWORD),
        ("dwYSize", wt.DWORD),
        ("dwXCountChars", wt.DWORD),
        ("dwYCountChars", wt.DWORD),
        ("dwFillAttribute", wt.DWORD),
        ("dwFlags", wt.DWORD),
        ("wShowWindow", wt.WORD),
        ("cbReserved2", wt.WORD),
        ("lpReserved2", ctypes.POINTER(ctypes.c_byte)),
        ("hStdInput", wt.HANDLE),
        ("hStdOutput", wt.HANDLE),
        ("hStdError", wt.HANDLE),
    ]


class STARTUPINFOEXW(ctypes.Structure):""", 1)
    t = t.replace('("StartupInfo", wt.STARTUPINFOW),', '("StartupInfo", STARTUPINFOW),', 1)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("STARTUPINFOW added")
else:
    print("already")
