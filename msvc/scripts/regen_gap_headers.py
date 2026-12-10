import os, re
inc = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\include"
os.makedirs(os.path.join(inc, "sys"), exist_ok=True)

def w(name, text):
    p = os.path.join(inc, name)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="ascii", newline=chr(10)).write(text)

common = """#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <io.h>
#include <process.h>
#include <direct.h>
#include <sys/types.h>
#include <sys/stat.h>
#include <fcntl.h>
typedef long ssize_t;
typedef int pid_t;
typedef unsigned short mode_t;
#ifndef _OFF_T_DEFINED
typedef long off_t;
#define _OFF_T_DEFINED
#endif
#define S_IRUSR _S_IREAD
#define S_IWUSR _S_IWRITE
#define S_IRGRP 0
#define S_IWGRP 0
#define S_IROTH 0
#define S_IWOTH 0
#define S_IXUSR 0
#define S_IXGRP 0
#define S_IXOTH 0
#define F_OK 0
#define R_OK 4
#define W_OK 2
#define X_OK 1
#define STDIN_FILENO 0
#define STDOUT_FILENO 1
#define STDERR_FILENO 2
"""

w("unistd.h", "#pragma once" + chr(10) + common + """
#ifdef __cplusplus
extern "C" {
#endif
int read(int, void *, unsigned int);
int write(int, const void *, unsigned int);
int close(int);
long lseek(int, long, int);
int unlink(const char *);
int rmdir(const char *);
char *getcwd(char *, int);
int chdir(const char *);
int access(const char *, int);
int isatty(int);
int dup(int);
int dup2(int, int);
int fileno(FILE *);
int getpid(void);
unsigned int sleep(unsigned int);
int usleep(unsigned int);
int pipe(int *);
long sysconf(int);
void *sbrk(long);
pid_t fork(void);
int getuid(void);
int geteuid(void);
int fsync(int);
int ftruncate(int, long);
long pread(int, void *, unsigned long, long);
long pwrite(int, const void *, unsigned long, long);
int readlink(const char *, char *, size_t);
int symlink(const char *, const char *);
int link(const char *, const char *);
int putenv_s(const char *, const char *);
int mkstemp(char *);
char *mkdtemp(char *);
FILE *popen(const char *, const char *);
int pclose(FILE *);
int kill(int, int);
char *realpath(const char *, char *);
#ifdef __cplusplus
}
#endif
#define alarm(x) 0
#define pause() 0
#define _SC_PAGESIZE 30
#define _SC_NPROCESSORS_ONLN 84
#define _SC_PHYS_PAGES 85
""")

w("sys/time.h", "#pragma once" + chr(10) + common + """
#ifndef GAP_MSVC_TIMEVAL_DEF
#define GAP_MSVC_TIMEVAL_DEF 1
struct timeval { long tv_sec; long tv_usec; };
#endif
struct timezone { int tz_minuteswest; int tz_dsttime; };
struct itimerval { struct timeval it_interval; struct timeval it_value; };
#define ITIMER_REAL 0
#define ITIMER_VIRTUAL 1
#define ITIMER_PROF 2
#ifdef __cplusplus
extern "C" {
#endif
int gettimeofday(struct timeval *tv, void *tz);
int setitimer(int which, const struct itimerval *new_value, struct itimerval *old_value);
#ifdef __cplusplus
}
#endif
""")

w("sys/resource.h", "#pragma once" + chr(10) + common + """
#include <sys/time.h>
struct rusage {
    struct timeval ru_utime;
    struct timeval ru_stime;
    long ru_maxrss, ru_ixrss, ru_idrss, ru_isrss;
    long ru_minflt, ru_majflt, ru_nswap, ru_inblock, ru_oublock;
    long ru_msgsnd, ru_msgrcv, ru_nsignals, ru_nvcsw, ru_nivcsw;
};
#define RUSAGE_SELF 0
#define RUSAGE_CHILDREN -1
#ifdef __cplusplus
extern "C" {
#endif
int getrusage(int who, struct rusage *usage);
#ifdef __cplusplus
}
#endif
""")

w("sys/wait.h", "#pragma once" + chr(10) + common + """
#include <sys/resource.h>
#define WNOHANG 1
#define WUNTRACED 2
#define WIFEXITED(s) (((s) & 0x7f) == 0)
#define WEXITSTATUS(s) (((s) & 0xff00) >> 8)
#define WIFSIGNALED(s) (((s) & 0x7f) != 0 && ((s) & 0x7f) != 0x7f)
#define WTERMSIG(s) ((s) & 0x7f)
#define WIFSTOPPED(s) (((s) & 0xff) == 0x7f)
#define WSTOPSIG(s) WEXITSTATUS(s)
#ifdef __cplusplus
extern "C" {
#endif
pid_t waitpid(pid_t, int *, int);
#ifdef __cplusplus
}
#endif
""")

w("sys/mman.h", "#pragma once" + chr(10) + common + """
#define PROT_NONE 0
#define PROT_READ 1
#define PROT_WRITE 2
#define PROT_EXEC 4
#define MAP_SHARED 1
#define MAP_PRIVATE 2
#define MAP_ANONYMOUS 0x20
#define MAP_ANON MAP_ANONYMOUS
#define MAP_FAILED ((void *)-1)
#define MADV_DONTNEED 4
#define MADV_NORMAL 0
#ifdef __cplusplus
extern "C" {
#endif
void *mmap(void *addr, size_t length, int prot, int flags, int fd, long offset);
int munmap(void *addr, size_t length);
int madvise(void *addr, size_t length, int advice);
int msync(void *addr, size_t length, int flags);
#ifdef __cplusplus
}
#endif
""")

w("sys/select.h", "#pragma once" + chr(10) + common + """
""")

w("sys/ioctl.h", "#pragma once" + chr(10) + common + """
#ifdef __cplusplus
extern "C" {
#endif
int ioctl(int fd, unsigned long request, ...);
#ifdef __cplusplus
}
#endif
""")

w("termios.h", "#pragma once" + chr(10) + common + """
typedef unsigned char cc_t;
typedef unsigned int speed_t;
typedef unsigned int tcflag_t;
#define NCCS 32
struct termios {
    tcflag_t c_iflag, c_oflag, c_cflag, c_lflag;
    cc_t c_line;
    cc_t c_cc[NCCS];
    speed_t c_ispeed, c_ospeed;
};
#define IGNBRK 1
#define BRKINT 2
#define IGNPAR 4
#define PARMRK 8
#define INPCK 16
#define ISTRIP 32
#define INLCR 64
#define IGNCR 128
#define ICRNL 256
#define IXON 512
#define IXOFF 1024
#define OPOST 1
#define ECHO 8
#define ECHONL 64
#define ICANON 2
#define ISIG 1
#define IEXTEN 0x8000
#define CS8 0x30
#define CREAD 0x80
#define CLOCAL 0x800
#define VINTR 0
#define VQUIT 1
#define VERASE 2
#define VKILL 3
#define VEOF 4
#define VMIN 5
#define VTIME 6
#define TCSANOW 0
#define TCSADRAIN 1
#define TCSAFLUSH 2
#ifdef __cplusplus
extern "C" {
#endif
int tcgetattr(int fd, struct termios *t);
int tcsetattr(int fd, int optional_actions, const struct termios *t);
int cfgetispeed(const struct termios *t);
int cfsetispeed(struct termios *t, speed_t speed);
int cfgetospeed(const struct termios *t);
int cfsetospeed(struct termios *t, speed_t speed);
#ifdef __cplusplus
}
#endif
""")

w("dirent.h", "#pragma once" + chr(10) + common + """
typedef struct gap_shim_DIR DIR;
struct dirent {
    unsigned long d_ino, d_off;
    unsigned short d_reclen;
    unsigned char d_type;
    char d_name[1024];
};
#define DT_UNKNOWN 0
#define DT_FIFO 1
#define DT_CHR 2
#define DT_DIR 4
#define DT_BLK 6
#define DT_REG 8
#define DT_LNK 10
#define DT_SOCK 12
#ifdef __cplusplus
extern "C" {
#endif
DIR *opendir(const char *name);
struct dirent *readdir(DIR *dirp);
int closedir(DIR *dirp);
int dirfd(DIR *dirp);
void rewinddir(DIR *dirp);
#ifdef __cplusplus
}
#endif
""")

w("dlfcn.h", "#pragma once" + chr(10) + common + """
#define RTLD_LAZY 1
#define RTLD_NOW 2
#define RTLD_GLOBAL 4
#define RTLD_LOCAL 0
#ifdef __cplusplus
extern "C" {
#endif
void *dlopen(const char *filename, int flags);
void *dlsym(void *handle, const char *symbol);
int dlclose(void *handle);
char *dlerror(void);
#ifdef __cplusplus
}
#endif
""")

w("pty.h", "#pragma once" + chr(10) + common + """
struct winsize { unsigned short ws_row, ws_col, ws_xpixel, ws_ypixel; };
#ifdef __cplusplus
extern "C" {
#endif
int openpty(int *amaster, int *aslave, char *name, const void *termp, const struct winsize *winp);
int forkpty(int *amaster, char *name, const void *termp, const struct winsize *winp);
#ifdef __cplusplus
}
#endif
""")

w("spawn.h", "#pragma once" + chr(10) + common + """
typedef struct { int dummy; } posix_spawn_file_actions_t;
typedef struct { int dummy; } posix_spawnattr_t;
#define POSIX_SPAWN_SETPGROUP 0x01
#define POSIX_SPAWN_SETSIGDEF 0x02
#define POSIX_SPAWN_SETSIGMASK 0x04
#ifdef __cplusplus
extern "C" {
#endif
int posix_spawn(pid_t *pid, const char *path, const void *file_actions, const void *attrp, char *const argv[], char *const envp[]);
int posix_spawn_file_actions_init(void *actions);
int posix_spawn_file_actions_destroy(void *actions);
int posix_spawn_file_actions_addchdir_np(void *actions, const char *path);
int posix_spawn_file_actions_addopen(void *actions, int fd, const char *path, int oflag, mode_t mode);
int posix_spawn_file_actions_adddup2(void *actions, int fd, int newfd);
int posix_spawn_file_actions_addclose(void *actions, int fd);
#ifdef __cplusplus
}
#endif
""")

w("poll.h", "#pragma once" + chr(10) + common + """
struct pollfd { int fd; short events; short revents; };
#define POLLIN 1
#define POLLOUT 2
#define POLLERR 4
#define POLLHUP 8
#define POLLNVAL 16
#ifdef __cplusplus
extern "C" {
#endif
int poll(struct pollfd *fds, unsigned long nfds, int timeout);
#ifdef __cplusplus
}
#endif
""")

w("sys/utsname.h", "#pragma once" + chr(10) + common + """
struct utsname { char sysname[64], nodename[64], release[64], version[64], machine[64]; };
#ifdef __cplusplus
extern "C" {
#endif
int uname(struct utsname *buf);
#ifdef __cplusplus
}
#endif
""")

# compat header without prewin windows includes
p = os.path.join(inc, "gap_msvc_compat.h")
t = open(p, encoding="ascii").read()
t = re.sub(r"#ifndef GAP_MSVC_PREWIN.*?#endif\n", "", t, flags=re.S)
if "GAP_MSVC_PREWIN" in t:
    t = t.split("#endif", 1)[1]
open(p, "w", encoding="ascii", newline=chr(10)).write(t)
print("headers regenerated without windows.h")
