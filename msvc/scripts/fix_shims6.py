import os
inc = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\include"
p = os.path.join(inc, "gap_msvc_compat.h")
t = open(p, encoding="ascii").read()
if "GAP_MSVC_SIGACTION" not in t:
    t += chr(10) + """
#ifndef GAP_MSVC_SIGACTION
#define GAP_MSVC_SIGACTION 1
struct sigaction {
    void (*sa_handler)(int);
    unsigned int sa_mask;
    int sa_flags;
};
typedef unsigned int sigset_t;
static __inline int sigemptyset(sigset_t *s) { if (s) *s = 0; return 0; }
static __inline int sigfillset(sigset_t *s) { if (s) *s = ~0u; return 0; }
static __inline int sigaddset(sigset_t *s, int sig) { (void)s; (void)sig; return 0; }
static __inline int sigdelset(sigset_t *s, int sig) { (void)s; (void)sig; return 0; }
static __inline int sigaction(int sig, const struct sigaction *act, struct sigaction *old) { (void)sig; (void)act; (void)old; return 0; }
static __inline int sigprocmask(int how, const sigset_t *set, sigset_t *old) { (void)how; (void)set; (void)old; return 0; }
#define SA_RESTART 0x10000000
#define SA_NOCLDSTOP 1
#endif
"""
    open(p, "w", encoding="ascii", newline=chr(10)).write(t)
print("sigaction shims added")

p = os.path.join(inc, "termios.h")
t = open(p, encoding="ascii").read()
if "ONLCR" not in t:
    t = t.replace("#define IXOFF 1024", "#define IXOFF 1024\n#define ONLCR 4\n#define OCRNL 8\n#define ONOCR 16\n#define ONLRET 32\n#define IXANY 2048\n#define IMAXBEL 0x2000")
    open(p, "w", encoding="ascii", newline=chr(10)).write(t)
print("termios flags added")

p = os.path.join(inc, "unistd.h")
t = open(p, encoding="ascii").read()
if "int fcntl(" not in t:
    t = t.replace("int kill(int, int);", "int kill(int, int);\nint fcntl(int, int, ...);")
    t = t.replace("#define alarm(x) 0", "#define alarm(x) 0\n#define F_SETFD 2\n#define F_GETFD 1\n#define FD_CLOEXEC 0\n#define F_SETFL 4\n#define F_GETFL 3\n#define O_NONBLOCK 0x4000")
    open(p, "w", encoding="ascii", newline=chr(10)).write(t)
print("fcntl added")

# shims.c: remove poll.h include and define poll with void*
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\src\shims.c"
t = open(p, encoding="utf-8").read()
t = t.replace('#include "poll.h"\n', "")
t = t.replace("int poll(struct pollfd *fds, unsigned long n, int timeout) { (void)fds; (void)n; (void)timeout; return -1; }",
              "int poll(void *fds, unsigned long n, int timeout) { (void)fds; (void)n; (void)timeout; return -1; }")
if "int fcntl(" not in t:
    t += chr(10) + "int fcntl(int fd, int cmd, ...) { (void)fd; (void)cmd; return 0; }" + chr(10)
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("shims.c poll/fcntl adjusted")
