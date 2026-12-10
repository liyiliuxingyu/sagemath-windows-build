import os, re
# remove environ definitions from shims.c
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\src\shims.c"
t = open(p, encoding="utf-8").read()
t = t.replace("char **environ = 0;" + chr(10) + "char ***_environ = 0;" + chr(10), "")
t = t.replace("char **environ = 0;" + chr(10), "")
t = t.replace("char ***_environ = 0;" + chr(10), "")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("environ removed from shims")

# patch gap.c environ loop
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\src\gap.c"
t = open(p, encoding="utf-8", errors="replace").read()
old = """    tmp = NEW_PREC(0);
    for (int i = 0; environ[i]; i++) {
        Char * p = strchr(environ[i], '=');"""
new = """    tmp = NEW_PREC(0);
#ifdef _WIN32
    char **gap_environ = *__p__environ();
#else
    char **gap_environ = environ;
#endif
    for (int i = 0; gap_environ[i]; i++) {
        Char * p = strchr(gap_environ[i], '=');"""
if old in t:
    t = t.replace(old, new, 1)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("gap.c environ patched")
else:
    print("gap.c pattern not found")
