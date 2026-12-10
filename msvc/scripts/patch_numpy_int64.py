import re
for path in (r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\rings\rational.pyx",
             r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\rings\integer.pyx"):
    t = open(path, encoding="utf-8").read()
    old = "cdef object numpy_long_interface = {'typestr': '=i4' if sizeof(long) == 4 else '=i8' }"
    new = ("# [local native-Windows port] NumPy 2 uses int64 as the default\n"
           "# integer type on Windows; keep the array interface at 64 bit so\n"
           "# that arrays built from Sage integers/rationals get the default dtype.\n"
           "cdef object numpy_long_interface = {'typestr': '=i8' }")
    if old in t:
        t = t.replace(old, new)
        # if 'sizeof' unresolved warning arises for unused import, leave as-is
        open(path, "w", encoding="utf-8", newline="\n").write(t)
        print("patched", path)
    else:
        print("pattern not found in", path)
