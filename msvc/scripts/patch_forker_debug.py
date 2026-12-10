p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\doctest\forker.py"
t = open(p, encoding="utf-8").read()
old = """        self._win32 = (sys.platform == "win32")
        if self._win32:
            import io
            self._capture = io.StringIO()
"""
new = """        self._win32 = (sys.platform == "win32")
        if self._win32:
            import io

            class _CaptureIO(io.StringIO):
                def close(self):
                    import traceback
                    traceback.print_stack(file=sys.__stderr__)
                    return super().close()

            self._capture = _CaptureIO()
"""
assert old in t
t = t.replace(old, new, 1)
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("debug capture added")
