p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\misc\cython.py"
t = open(p, encoding="utf-8").read()
old = """    if verbose >= 0:
        sys.stderr.write(distutils_messages)
        sys.stderr.flush()"""
new = """    if verbose > 0 or (verbose >= 0 and sys.platform != "win32"):
        # [local native-Windows patch] MSVC compilers always print some
        # chatter (warnings, "Generating code", ...).  For verbose=0 keep
        # cython() quiet on Windows so that doctests do not see it.
        sys.stderr.write(distutils_messages)
        sys.stderr.flush()"""
if old in t:
    t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("cython.py quiet output patched")
else:
    print("pattern not found")
