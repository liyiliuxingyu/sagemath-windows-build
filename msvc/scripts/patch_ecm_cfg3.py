p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\build\ecm\config.h"
t = open(p, encoding="ascii").read()
if "HAVE_SYS_TIME_H" not in t:
    t = t.replace("#define HAVE_STDC_HEADERS", "") if "HAVE_STDC_HEADERS" in t else t
    t += "#define HAVE_SYS_TIME_H 1" + chr(10)
    t += "#define HAVE_SYS_RESOURCE_H 1" + chr(10)
    open(p, "w", encoding="ascii", newline=chr(10)).write(t)
    print("sys/time defines added")
h = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\build\ecm\msvc_compat_ecm.h"
c = open(h, encoding="ascii").read()
if "htole32" not in c:
    c += chr(10) + "/* [local native-Windows patch] little-endian host macros */" + chr(10)
    c += "#ifndef htole32" + chr(10)
    c += "#define htole32(x) (x)" + chr(10)
    c += "#define le32toh(x) (x)" + chr(10)
    c += "#define htole64(x) (x)" + chr(10)
    c += "#define le64toh(x) (x)" + chr(10)
    c += "#endif" + chr(10)
    open(h, "w", encoding="ascii", newline=chr(10)).write(c)
    print("endian macros added")
