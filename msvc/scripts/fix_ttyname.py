import os
inc = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\include"
p = os.path.join(inc, "unistd.h")
t = open(p, encoding="ascii").read()
if "ttyname" not in t:
    t = t.replace("char *realpath(const char *, char *);", "char *realpath(const char *, char *);\nchar *ttyname(int);")
    open(p, "w", encoding="ascii", newline=chr(10)).write(t)
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\src\shims.c"
t = open(p, encoding="utf-8").read()
if "ttyname" not in t:
    t += chr(10) + 'char *ttyname(int fd) { (void)fd; return (char *)0; }' + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("ttyname added")
