p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\doctest\forker.py"
t = open(p, encoding="utf-8").read()
old = """        if self._win32:
            result = self._capture.getvalue()[self.position:]
            self.position = len(self._capture.getvalue())
        else:
            sys.stdout.flush()
            self.outfile.seek(self.position)
            result = self.outfile.read()
            self.position = self.outfile.tell()
        if not result.endswith(b"\n"):
            result += b"\n"
        return bytes_to_str(result)
"""
new = """        if self._win32:
            result = self._capture.getvalue()[self.position:]
            self.position = len(self._capture.getvalue())
            if not result.endswith("\n"):
                result += "\n"
            return result
        sys.stdout.flush()
        self.outfile.seek(self.position)
        result = self.outfile.read()
        self.position = self.outfile.tell()
        if not result.endswith(b"\n"):
            result += b"\n"
        return bytes_to_str(result)
"""
assert old in t, "getvalue block not found"
t = t.replace(old, new, 1)
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("getvalue fixed for win32")
