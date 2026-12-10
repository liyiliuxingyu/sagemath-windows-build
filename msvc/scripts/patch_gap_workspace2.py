p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\interfaces\gap.py"
t = open(p, encoding="utf-8").read()
old = """        # -L: restore a saved workspace (TODO: Use remote workspace)
        if use_workspace_cache and server is None:
            cmd += f" -L {WORKSPACE}\""""
new = """        # -L: restore a saved workspace (TODO: Use remote workspace)
        if self.__use_workspace_cache and server is None:
            cmd += f" -L {WORKSPACE}\""""
if old in t:
    t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("workspace -L condition patched")
else:
    print("pattern not found")
    for i, line in enumerate(t.split(chr(10)), 1):
        if "-L {WORKSPACE}" in line:
            print(i, repr(line))
