p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\libs\gap\sage.gaprc"
t = open(p, encoding="utf-8").read()
import re
start = t.find("# [native-Windows port]")
if start == -1:
    start = t.find("for p in _autoloads do")
end = t.find("od;", start)
if start != -1 and end != -1:
    new_block = """# [native-Windows port] The official GAP installation contains several of
# these packages, but they require GAP kernel modules (dynamic loading) which
# the native MSVC build of GAP does not support, and the Cygwin-built modules
# cannot be loaded anyway.  Skipping the autoloads lets libgap initialise.
# (The corresponding GAP functionality will be unavailable on Windows.)
_autoloads := [];"""
    t = t[:start] + new_block + t[end+3:]
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("autoloads disabled")
else:
    print("pattern not found")
