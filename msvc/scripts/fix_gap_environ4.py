p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\src\gap.c"
t = open(p, encoding="utf-8", errors="replace").read()
t = t.replace("MakeStringWithLen(environ[i], p - environ[i])", "MakeStringWithLen(gap_environ[i], p - gap_environ[i])")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("gap.c remaining environ refs patched")
