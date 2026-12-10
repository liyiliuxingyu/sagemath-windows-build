p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\misc\cachefunc.pyx"
t = open(p, encoding="utf-8").read()
old = """        if not dir or dir[-1] != '/':
            dir += '/'
        self._dir = dir"""
new = """        if not dir or (dir[-1] != '/' and dir[-1] != os.sep):
            # [local native-Windows port] accept the native os.sep as a
            # trailing separators well, otherwise mixed separators corrupt the
            # file names below.
            dir += '/'
        self._dir = dir"""
if old in t:
    t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("FileCache separator patched")
else:
    print("FileCache pattern not found")
