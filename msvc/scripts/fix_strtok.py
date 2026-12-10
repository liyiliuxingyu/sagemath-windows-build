p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\include\gap_msvc_compat.h"
t = open(p, encoding="ascii").read()
if "strtok_r" not in t:
    t += chr(10) + "#define strtok_r strtok_s" + chr(10)
    open(p, "w", encoding="ascii", newline=chr(10)).write(t)
print("strtok_r shim added")
