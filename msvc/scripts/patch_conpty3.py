p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\conpty.py"
t = open(p, encoding="utf-8").read()
if "def read_nowait" not in t:
    old = '''    def read(self, timeout=1.0):
        import msvcrt
        # msvcrt.read on a pipe handle needs the numeric handle; use ReadFile.
        buf = ctypes.create_string_buffer(8192)
        got = wt.DWORD(0)
        with self._lock:
            ok = _k32.ReadFile(self._h_out_r, buf, 8192,
                               ctypes.byref(got), None)
            if not ok:
                return b""
            return buf.raw[:got.value]
'''
    new = '''    def read_nowait(self):
        """Read whatever is available on the pseudoconsole output pipe."""
        avail = wt.DWORD(0)
        with self._lock:
            ok = _k32.PeekNamedPipe(self._h_out_r, None, 0, None,
                                    ctypes.byref(avail), None)
            if not ok or avail.value == 0:
                return b""
            buf = ctypes.create_string_buffer(avail.value)
            got = wt.DWORD(0)
            if not _k32.ReadFile(self._h_out_r, buf, avail.value,
                                 ctypes.byref(got), None):
                return b""
            return buf.raw[:got.value]

    def read(self):
        return self.read_nowait()
'''
    if old in t:
        t = t.replace(old, new, 1)
        t = t.replace("_k32.GetExitCodeProcess.argtypes", "_k32.PeekNamedPipe.argtypes = [wt.HANDLE, ctypes.c_void_p, wt.DWORD, ctypes.POINTER(wt.DWORD), ctypes.POINTER(wt.DWORD), ctypes.c_void_p]
_k32.GetExitCodeProcess.argtypes", 1)
        open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
        print("read_nowait added")
    else:
        print("read block not found")
else:
    print("already")
