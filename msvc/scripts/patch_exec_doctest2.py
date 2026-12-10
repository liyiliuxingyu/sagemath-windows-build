p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\libs\gap\element.pyx"
t = open(p, encoding="utf-8").read()
old = """            sage: libgap_exec = libgap.eval("Exec")
            # [local native-Windows port] GAP's Exec() needs subprocess
            # support; the native build disables it (GAP_DISABLE_SUBPROCESS_CODE)
            sage: libgap_exec('echo hello from the shell')  # optional - gap_exec
            hello from the shell"""
new = """            # [local native-Windows port] GAP's Exec() needs subprocess
            # support; the native build disables it (GAP_DISABLE_SUBPROCESS_CODE)
            sage: libgap_exec = libgap.eval("Exec")
            sage: libgap_exec('echo hello from the shell')  # optional - gap_exec
            hello from the shell"""
if old in t:
    t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("comment moved")
else:
    print("pattern not found")
