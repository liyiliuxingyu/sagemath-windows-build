import re
# shims.c include order: winsock2, windows first; define timeval guard
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\src\shims.c"
t = open(p, encoding="utf-8").read()
if "GAP_MSVC_TIMEVAL_DEF" not in t:
    t = t.replace("#include <winsock2.h>\n#include <windows.h>\n",
                  "#include <winsock2.h>\n#include <windows.h>\n#define GAP_MSVC_TIMEVAL_DEF 1\n")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("shims.c include order fixed")

# revert LoadString rename
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\src\saveload.c"
t = open(p, encoding="utf-8", errors="replace").read()
t = t.replace("GAP_LoadString(", "LoadString(")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("saveload LoadString reverted")

# termios VINTR etc added already. Add kill/realpath to shims.c
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\src\shims.c"
t = open(p, encoding="utf-8").read()
if "int kill(int" not in t:
    t += chr(10) + "int kill(int pid, int sig) { (void)pid; (void)sig; return -1; }" + chr(10)
    t += "char *realpath(const char *path, char *resolved) { return _fullpath(resolved, path, 4096); }" + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("shims.c extra functions added")
