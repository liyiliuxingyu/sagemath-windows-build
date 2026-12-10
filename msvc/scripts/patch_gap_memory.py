p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\env.py"
t = open(p, encoding="utf-8").read()
old = "SAGE_GAP_MEMORY = var('SAGE_GAP_MEMORY', None)"
new = '''# [local native-Windows port] GAP's default 64 MB workspace is too small for
# a number of standard computations (e.g. PGU(8,2)); the MSVC build then
# crashes with an access violation instead of raising a clean out-of-memory
# error.  Use a larger default on Windows; it stays overridable through the
# environment variable.
if sys.platform == "win32":
    SAGE_GAP_MEMORY = var('SAGE_GAP_MEMORY', "256m")
else:
    SAGE_GAP_MEMORY = var('SAGE_GAP_MEMORY', None)'''
if old in t:
    t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("env.py SAGE_GAP_MEMORY patched")
else:
    print("pattern not found")
