p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\interfaces\gp.py"
t = open(p, encoding="utf-8").read()
old = """        return 'read("%s")' % filename"""
new = """        # [local native-Windows port] GP string literals treat backslash as an
        # escape character; use forward slashes for the temporary path.
        return 'read("%s")' % filename.replace("\\\\", "/")"""
if old in t:
    t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("gp.py read path patched")
else:
    print("pattern not found")
