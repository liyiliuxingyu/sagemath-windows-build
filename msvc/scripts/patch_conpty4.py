p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\conpty.py"
lines = open(p, encoding="utf-8").read().split(chr(10))
start = None
end = None
for i, line in enumerate(lines):
    if line.strip().startswith("def read(self"):
        start = i
    if start is not None and line.strip() == "return buf.raw[:got.value]":
        end = i
        break
print("start,end:", start, end)
if start is not None and end is not None:
    new = [
        "    def read_nowait(self):",
        '        """Read whatever is available on the pseudoconsole output pipe."""',
        "        avail = wt.DWORD(0)",
        "        with self._lock:",
        "            ok = _k32.PeekNamedPipe(self._h_out_r, None, 0, None,",
        "                                    ctypes.byref(avail), None)",
        "            if not ok or avail.value == 0:",
        '                return b""',
        "            buf = ctypes.create_string_buffer(avail.value)",
        "            got = wt.DWORD(0)",
        "            if not _k32.ReadFile(self._h_out_r, buf, avail.value,",
        "                                 ctypes.byref(got), None):",
        '                return b""',
        "            return buf.raw[:got.value]",
        "",
        "    def read(self):",
        "        return self.read_nowait()",
    ]
    lines[start:end + 1] = new
    t = chr(10).join(lines)
    if "PeekNamedPipe.argtypes" not in t:
        t = t.replace("_k32.GetExitCodeProcess.argtypes", "_k32.PeekNamedPipe.argtypes = [wt.HANDLE, ctypes.c_void_p, wt.DWORD, ctypes.POINTER(wt.DWORD), ctypes.POINTER(wt.DWORD), ctypes.c_void_p]" + chr(10) + "_k32.GetExitCodeProcess.argtypes", 1)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("read methods replaced")
