p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\build\config.h"
t = open(p, encoding="utf-8", errors="replace").read()
t2 = t.replace("#define SIZEOF_LONG 8", "#define SIZEOF_LONG 4")
if t2 != t:
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t2)
    print("SIZEOF_LONG corrected to 4")
else:
    print("pattern not found; current lines:")
    for line in t.split(chr(10)):
        if "SIZEOF_LONG" in line:
            print(line)
