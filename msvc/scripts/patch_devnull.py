import re, os

# 1) forker: remove debug subclass
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\doctest\forker.py"
t = open(p, encoding="utf-8").read()
old = """        self._win32 = (sys.platform == "win32")
        if self._win32:
            import io

            class _CaptureIO(io.StringIO):
                def close(self):
                    import traceback
                    traceback.print_stack(file=sys.__stderr__)
                    return super().close()

            self._capture = _CaptureIO()
"""
new = """        self._win32 = (sys.platform == "win32")
        if self._win32:
            import io
            self._capture = io.StringIO()
"""
assert old in t
t = t.replace(old, new, 1)
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("forker debug removed")

# 2) sage_timeit.py: use os.devnull
p2 = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\misc\sage_timeit.py"
t2 = open(p2, encoding="utf-8").read()
if "sys.stdout = open(os.devnull, 'w')" not in t2:
    old2 = "        sys.stdout = open('/dev/null', 'w')"
    new2 = "        sys.stdout = open(os.devnull, 'w')"
    assert old2 in t2
    t2 = t2.replace(old2, new2, 1)
    if "import os" not in t2.split("import sys")[0]:
        t2 = t2.replace("import sys\n", "import os\nimport sys\n", 1)
    open(p2, "w", encoding="utf-8", newline=chr(10)).write(t2)
    print("sage_timeit patched")
else:
    print("sage_timeit already")

# 3) other /dev/null uses in sage
hits = []
for root, dirs, files in os.walk(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage"):
    for f in files:
        if f.endswith((".py", ".pyx")):
            path = os.path.join(root, f)
            try:
                txt = open(path, encoding="utf-8", errors="replace").read()
            except OSError:
                continue
            if "/dev/null" in txt:
                hits.append(path)
print("other /dev/null files:", len(hits))
for h in hits[:20]:
    print(" ", h)
