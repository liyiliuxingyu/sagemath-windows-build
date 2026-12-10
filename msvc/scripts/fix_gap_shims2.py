import os
inc = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\include"
def rt(p, t):
    open(p, "w", encoding="ascii", newline=chr(10)).write(t)

# common header: winsock2 before windows
p = os.path.join(inc, "unistd.h")
t = open(p, encoding="ascii").read()
t = t.replace("#include <windows.h>\n", "#include <winsock2.h>\n#include <windows.h>\n")
t = t.replace("#include <windows.h>\n#include <winsock2.h>\n", "#include <winsock2.h>\n#include <windows.h>\n")
# remove execv/execvp/gethostname lines
import re
t = re.sub(r"int execv\(const char \*, char \*const\[\]\);\n", "", t)
t = re.sub(r"int execvp\(const char \*, char \*const\[\]\);\n", "", t)
t = re.sub(r"int gethostname\(char \*, size_t\);\n", "", t)
if "mkstemp" not in t:
    t = t.replace("int putenv_s(const char *, const char *);",
                  "int putenv_s(const char *, const char *);\nint mkstemp(char *);\nchar *mkdtemp(char *);")
rt(p, t)
print("unistd fixed")

# other headers include windows.h: make sure winsock2 comes first
for name in ["sys/time.h", "sys/mman.h"]:
    p = os.path.join(inc, name)
    t = open(p, encoding="ascii").read()
    t = t.replace("#include <windows.h>\n", "")
    rt(p, t)
print("time/mman adjusted")

# compat header: extra signal constants
p = os.path.join(inc, "gap_msvc_compat.h")
t = open(p, encoding="ascii").read()
if "SIGKILL" not in t:
    t += chr(10) + "#ifndef SIGKILL" + chr(10) + "#define SIGKILL 9" + chr(10) + "#endif" + chr(10)
    t += "#ifndef SIGTERM\n#define SIGTERM 15\n#endif\n"
    t += "#ifndef SIGHUP\n#define SIGHUP 1\n#endif\n"
    t += "#ifndef SIGQUIT\n#define SIGQUIT 3\n#endif\n"
    t += "#ifndef SIGPIPE\n#define SIGPIPE 13\n#endif\n"
    t += "#ifndef SIGALRM\n#define SIGALRM 14\n#endif\n"
    t += "#ifndef SIGBUS\n#define SIGBUS 7\n#endif\n"
    t += "#ifndef SIGCHLD\n#define SIGCHLD 17\n#endif\n"
    t += "#ifndef SIGCONT\n#define SIGCONT 18\n#endif\n"
    t += "#ifndef SIGSTOP\n#define SIGSTOP 19\n#endif\n"
    rt(p, t)
print("compat signals added")
