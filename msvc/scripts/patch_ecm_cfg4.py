h = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\build\ecm\msvc_compat_ecm.h"
c = open(h, encoding="ascii").read()
if "WIN32_LEAN_AND_MEAN" not in c:
    c = c.replace("#pragma once", "#pragma once" + chr(10) + "#define WIN32_LEAN_AND_MEAN 1", 1)
    open(h, "w", encoding="ascii", newline=chr(10)).write(c)
    print("WIN32_LEAN_AND_MEAN added")
else:
    print("already")
