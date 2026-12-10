import os, re
inc = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\include"
p = os.path.join(inc, "gap_msvc_compat.h")
t = open(p, encoding="ascii").read()
if "GAP_DISABLE_SUBPROCESS_CODE" not in t:
    t += chr(10) + "#ifndef GAP_DISABLE_SUBPROCESS_CODE" + chr(10) + "#define GAP_DISABLE_SUBPROCESS_CODE 1" + chr(10) + "#endif" + chr(10)
if "S_ISDIR" not in t:
    t += chr(10) + """#ifndef S_ISDIR
#define S_ISDIR(m) (((m) & _S_IFMT) == _S_IFDIR)
#define S_ISREG(m) (((m) & _S_IFMT) == _S_IFREG)
#define S_ISLNK(m) 0
#define S_ISCHR(m) (((m) & _S_IFMT) == _S_IFCHR)
#define S_ISBLK(m) 0
#define S_ISFIFO(m) 0
#define S_ISSOCK(m) 0
#endif
"""
open(p, "w", encoding="ascii", newline=chr(10)).write(t)
print("compat: subprocess disabled + S_IS macros")

# patch sysfiles.c stat/lstat/mkdir
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\src\sysfiles.c"
t = open(p, encoding="utf-8", errors="replace").read()
n1 = t.count("stat(")
t = re.sub(r"(?<![_A-Za-z])stat\(", "_stat(", t)
t = re.sub(r"(?<![_A-Za-z])lstat\(", "_stat(", t)
t = re.sub(r"mkdir\(([^,]+),\s*[0-9]+\)", r"_mkdir(\1)", t)
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("sysfiles stat patched, stat occurrences:", n1)
