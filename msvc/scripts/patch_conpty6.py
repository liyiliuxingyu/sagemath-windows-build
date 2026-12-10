p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\conpty.py"
t = open(p, encoding="utf-8").read()
if "ReadFile.argtypes" not in t:
    t = t.replace("_k32.PeekNamedPipe.argtypes", """_k32.ReadFile.argtypes = [wt.HANDLE, ctypes.c_void_p, wt.DWORD,
                           ctypes.POINTER(wt.DWORD), ctypes.c_void_p]
_k32.WriteFile.argtypes = [wt.HANDLE, ctypes.c_void_p, wt.DWORD,
                           ctypes.POINTER(wt.DWORD), ctypes.c_void_p]
_k32.PeekNamedPipe.argtypes""", 1)
    old_write = '''    def write(self, data: bytes):
        with self._lock:
            if isinstance(data, str):
                data = data.encode("utf-8", "replace")
            _k32.WriteFile(self._h_in_w, data, len(data),
                           ctypes.byref(wt.DWORD(0)), None)
'''
    new_write = '''    def write(self, data: bytes):
        with self._lock:
            if isinstance(data, str):
                data = data.encode("utf-8", "replace")
            written = wt.DWORD(0)
            _k32.WriteFile(self._h_in_w, data, len(data),
                           ctypes.byref(written), None)
'''
    if old_write in t:
        t = t.replace(old_write, new_write, 1)
        print("write fixed")
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("ReadFile/WriteFile argtypes added")
else:
    print("already")
