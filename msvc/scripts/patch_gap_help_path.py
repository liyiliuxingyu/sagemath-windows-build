p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\interfaces\gap.py"
t = open(p, encoding="utf-8").read()
old = """        self.eval(r'\\$SAGE.tempfile := "%s";' % tmp_to_use)"""
new = """        # [local native-Windows port] GAP string literals treat backslash as
        # an escape character; use forward slashes for the temporary file path.
        self.eval(r'\\$SAGE.tempfile := "%s";' % tmp_to_use.replace("\\\\", "/"))"""
if old in t:
    t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("help path patched")
else:
    print("pattern not found")
    for i, line in enumerate(t.split(chr(10)), 1):
        if "SAGE.tempfile" in line:
            print(i, repr(line))
