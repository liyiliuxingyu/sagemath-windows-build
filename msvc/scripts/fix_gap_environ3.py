p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\src\gap.c"
t = open(p, encoding="utf-8", errors="replace").read()
old = """#ifdef _WIN32
    char **gap_environ = *__p__environ();"""
new = """#ifdef _WIN32
    extern char ***__p__environ(void);
    char **gap_environ = *__p__environ();"""
if old in t:
    t = t.replace(old, new, 1)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("gap.c declaration added")
else:
    print("pattern not found")
