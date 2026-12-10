import os

# remove shadowing stub for sys/types.h (UCRT has its own)
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\include\sys\types.h"
if os.path.exists(p):
    os.remove(p)
    print("removed stub sys/types.h")

compat = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\gap_msvc_compat.h"
h = open(compat, encoding="ascii").read()
if "SIGALRM" not in h:
    h += chr(10) + "/* POSIX signal compatibility for sage.libs.gap.util on Windows */" + chr(10)
    h += "#ifndef SIGALRM" + chr(10) + "#define SIGALRM 14" + chr(10) + "#endif" + chr(10)
    h += "#ifndef SIGCHLD" + chr(10) + "#define SIGCHLD 17" + chr(10) + "#endif" + chr(10)
    h += "#ifndef sigset_t" + chr(10) + "typedef int sigset_t;" + chr(10) + "#endif" + chr(10)
    h += "#ifndef _SAGE_SIGACTION_DEFINED" + chr(10)
    h += "#define _SAGE_SIGACTION_DEFINED 1" + chr(10)
    h += "struct sigaction {" + chr(10)
    h += "    void (*sa_handler)(int);" + chr(10)
    h += "    sigset_t sa_mask;" + chr(10)
    h += "    int sa_flags;" + chr(10)
    h += "};" + chr(10)
    h += "typedef struct sigaction sigaction_t;" + chr(10)
    h += "static __inline int sigaction(int sig, const struct sigaction *act, struct sigaction *old)" + chr(10)
    h += "{ (void)sig; (void)act; (void)old; return 0; }" + chr(10)
    h += "static __inline int sigemptyset(sigset_t *set) { (void)set; return 0; }" + chr(10)
    h += "static __inline int sigaddset(sigset_t *set, int sig) { (void)set; (void)sig; return 0; }" + chr(10)
    h += "static __inline int sigprocmask(int how, const sigset_t *set, sigset_t *old) { (void)how; (void)set; (void)old; return 0; }" + chr(10)
    h += "#endif" + chr(10)
    open(compat, "w", encoding="ascii", newline=chr(10)).write(h)
    print("signal compat added")
else:
    print("already")
