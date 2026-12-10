p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\interfaces\gap.py"
t = open(p, encoding="utf-8").read()
old = """        return 'Read("%s");' % filename"""
new = """        # [local native-Windows port] GAP string literals treat backslash as
        # an escape character; use forward slashes for the temporary path.
        return 'Read("%s");' % filename.replace("\\\\", "/")"""
if old in t:
    t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("gap.py Read path patched")
else:
    print("pattern not found")
