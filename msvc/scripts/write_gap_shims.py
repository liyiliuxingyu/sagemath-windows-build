import os
inc = r"D:\sn\winports\gap-msvc\include"
os.makedirs(inc, exist_ok=True)
os.makedirs(os.path.join(inc, "sys"), exist_ok=True)

def w(name, text):
    p = os.path.join(inc, name)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="ascii", newline=chr(10)).write(text)

common = """#pragma once
#ifndef GAP_MSVC_SHIM_
#define GAP_MSVC_SHIM_
#include <stddef.h>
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
#include <winsock2.h>
#include <windows.h>
typedef long ssize_t;
typedef int pid_t;
typedef long long off_t64;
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
"""

w("gap_shim_common.h", common)

w("unistd.h", common + """
#ifndef F_OK
#define F_OK 0
#endif
#define R_OK 4
#define W_OK 2
#define X_OK 1
#define STDIN_FILENO 0
#define STDOUT_FILENO 1
#define STDERR_FILENO 2

#ifdef __cplusplus
extern "C" {
#endif
int gap_shim_read(int, void *, unsigned int);
int gap_shim_write(int, const void *, unsigned int);
int gap_shim_close(int);
long gap_shim_lseek(int, long, int);
int gap_shim_unlink(const char *);
int gap_shim_rmdir(const char *);
char *gap_shim_getcwd(char *, int);
int gap_shim_chdir(const char *);
int gap_shim_access(const char *, int);
int gap_shim_isatty(int);
int gap_shim_dup(int);
int gap_shim_dup2(int, int);
int gap_shim_fileno(FILE *);
int gap_shim_getpid(void);
unsigned int gap_shim_sleep(unsigned int);
int gap_shim_usleep(unsigned int);
int gap_shim_pipe(int *);
long gap_shim_sysconf(int);
void *gap_shim_sbrk(long);
pid_t gap_shim_fork(void);
int gap_shim_execv(const char *, char *const[]);
int gap_shim_execvp(const char *, char *const[]);
int gap_shim_getuid(void);
int gap_shim_geteuid(void);
int gap_shim_gethostname(char *, size_t);
int gap_shim_fsync(int);
int gap_shim_ftruncate(int, long);
long gap_shim_pread(int, void *, unsigned long, long);
long gap_shim_pwrite(int, const void *, unsigned long, long);
int gap_shim_readlink(const char *, char *, size_t);
int gap_shim_symlink(const char *, const char *);
int gap_shim_link(const char *, const char *);
int gap_shim_putenv_s(const char *, const char *);
#ifdef __cplusplus
}
#endif
#define read gap_shim_read
#define write gap_shim_write
#define close gap_shim_close
#define lseek gap_shim_lseek
#define unlink gap_shim_unlink
#define rmdir gap_shim_rmdir
#define getcwd gap_shim_getcwd
#define chdir gap_shim_chdir
#define access gap_shim_access
#define isatty gap_shim_isatty
#define dup gap_shim_dup
#define dup2 gap_shim_dup2
#define fileno gap_shim_fileno
#define getpid gap_shim_getpid
#define sleep gap_shim_sleep
#define usleep gap_shim_usleep
#define pipe gap_shim_pipe
#define sysconf gap_shim_sysconf
#define sbrk gap_shim_sbrk
#define fork gap_shim_fork
#define execv gap_shim_execv
#define execvp gap_shim_execvp
#define getuid gap_shim_getuid
#define geteuid gap_shim_geteuid
#define gethostname gap_shim_gethostname
#define fsync gap_shim_fsync
#define ftruncate gap_shim_ftruncate
#define pread gap_shim_pread
#define pwrite gap_shim_pwrite
#define readlink gap_shim_readlink
#define symlink gap_shim_symlink
#define link gap_shim_link
#define alarm(x) 0
#define pause() 0
#define _SC_PAGESIZE 30
#define _SC_NPROCESSORS_ONLN 84
#define _SC_PHYS_PAGES 85
""")

w("sys/time.h", common + """
#ifndef GAP_MSVC_TIMEVAL_DEFINED
#define GAP_MSVC_TIMEVAL_DEFINED
struct timeval { long tv_sec; long tv_usec; };
#endif
#ifndef GAP_MSVC_TIMEZONE_DEFINED
#define GAP_MSVC_TIMEZONE_DEFINED
struct timezone { int tz_minuteswest; int tz_dsttime; };
#endif
#ifdef __cplusplus
extern "C" {
#endif
int gap_shim_gettimeofday(struct timeval *tv, void *tz);
int gap_shim_setitimer(int which, const struct itimerval *new_value, struct itimerval *old_value);
#ifdef __cplusplus
}
#endif
#define gettimeofday gap_shim_gettimeofday
struct itimerval { struct timeval it_interval; struct timeval it_value; };
#define ITIMER_REAL 0
#define ITIMER_VIRTUAL 1
#define ITIMER_PROF 2
#define setitimer gap_shim_setitimer
""")

w("sys/resource.h", common + """
struct rusage {
    struct timeval ru_utime;
    struct timeval ru_stime;
    long ru_maxrss;
    long ru_ixrss;
    long ru_idrss;
    long ru_isrss;
    long ru_minflt;
    long ru_majflt;
    long ru_nswap;
    long ru_inblock;
    long ru_oublock;
    long ru_msgsnd;
    long ru_msgrcv;
    long ru_nsignals;
    long ru_nvcsw;
    long ru_nivcsw;
};
#define RUSAGE_SELF 0
#define RUSAGE_CHILDREN -1
#ifdef __cplusplus
extern "C" {
#endif
int gap_shim_getrusage(int who, struct rusage *usage);
#ifdef __cplusplus
}
#endif
#define getrusage gap_shim_getrusage
""")

w("sys/wait.h", common + """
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
pid_t gap_shim_waitpid(pid_t, int *, int);
#ifdef __cplusplus
}
#endif
#define waitpid gap_shim_waitpid
""")

w("sys/mman.h", common + """
#define PROT_NONE 0
#define PROT_READ 1
#define PROT_WRITE 2
#define PROT_EXEC 4
#define MAP_SHARED 1
#define MAP_PRIVATE 2
#define MAP_ANONYMOUS 0x20
#define MAP_ANON MAP_ANONYMOUS
#define MAP_FAILED ((void *)-1)
#ifdef __cplusplus
extern "C" {
#endif
void *gap_shim_mmap(void *addr, size_t length, int prot, int flags, int fd, long offset);
int gap_shim_munmap(void *addr, size_t length);
int gap_shim_madvise(void *addr, size_t length, int advice);
int gap_shim_msync(void *addr, size_t length, int flags);
#ifdef __cplusplus
}
#endif
#define mmap gap_shim_mmap
#define munmap gap_shim_munmap
#define madvise gap_shim_madvise
#define msync gap_shim_msync
#define MADV_DONTNEED 4
#define MADV_NORMAL 0
""")

w("sys/select.h", common + """
#include <winsock2.h>
#ifdef __cplusplus
extern "C" {
#endif
int gap_shim_select(int nfds, fd_set *readfds, fd_set *writefds, fd_set *exceptfds, struct timeval *timeout);
#ifdef __cplusplus
}
#endif
#define select gap_shim_select
""")

w("sys/ioctl.h", common + """
#ifdef __cplusplus
extern "C" {
#endif
int gap_shim_ioctl(int fd, unsigned long request, ...);
#ifdef __cplusplus
}
#endif
#define ioctl gap_shim_ioctl
""")

w("termios.h", common + """
typedef unsigned char cc_t;
typedef unsigned int speed_t;
typedef unsigned int tcflag_t;
#define NCCS 32
struct termios {
    tcflag_t c_iflag;
    tcflag_t c_oflag;
    tcflag_t c_cflag;
    tcflag_t c_lflag;
    cc_t c_line;
    cc_t c_cc[NCCS];
    speed_t c_ispeed;
    speed_t c_ospeed;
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
#define VTIME 5
#define VMIN 6
#define TCSANOW 0
#define TCSADRAIN 1
#define TCSAFLUSH 2
#ifdef __cplusplus
extern "C" {
#endif
int gap_shim_tcgetattr(int fd, struct termios *t);
int gap_shim_tcsetattr(int fd, int optional_actions, const struct termios *t);
int gap_shim_cfgetispeed(const struct termios *t);
int gap_shim_cfsetispeed(struct termios *t, speed_t speed);
int gap_shim_cfgetospeed(const struct termios *t);
int gap_shim_cfsetospeed(struct termios *t, speed_t speed);
#ifdef __cplusplus
}
#endif
#define tcgetattr gap_shim_tcgetattr
#define tcsetattr gap_shim_tcsetattr
#define cfgetispeed gap_shim_cfgetispeed
#define cfsetispeed gap_shim_cfsetispeed
#define cfgetospeed gap_shim_cfgetospeed
#define cfsetospeed gap_shim_cfsetospeed
""")

w("dirent.h", common + """
typedef struct gap_shim_DIR DIR;
struct dirent {
    unsigned long d_ino;
    unsigned long d_off;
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
DIR *gap_shim_opendir(const char *name);
struct dirent *gap_shim_readdir(DIR *dirp);
int gap_shim_closedir(DIR *dirp);
int gap_shim_dirfd(DIR *dirp);
void gap_shim_rewinddir(DIR *dirp);
#ifdef __cplusplus
}
#endif
#define opendir gap_shim_opendir
#define readdir gap_shim_readdir
#define closedir gap_shim_closedir
#define dirfd gap_shim_dirfd
#define rewinddir gap_shim_rewinddir
""")

w("dlfcn.h", common + """
#define RTLD_LAZY 1
#define RTLD_NOW 2
#define RTLD_GLOBAL 4
#define RTLD_LOCAL 0
#ifdef __cplusplus
extern "C" {
#endif
void *gap_shim_dlopen(const char *filename, int flags);
void *gap_shim_dlsym(void *handle, const char *symbol);
int gap_shim_dlclose(void *handle);
char *gap_shim_dlerror(void);
#ifdef __cplusplus
}
#endif
#define dlopen gap_shim_dlopen
#define dlsym gap_shim_dlsym
#define dlclose gap_shim_dlclose
#define dlerror gap_shim_dlerror
""")

w("pty.h", common + """
#ifdef __cplusplus
extern "C" {
#endif
int gap_shim_openpty(int *amaster, int *aslave, char *name, const struct termios *termp, const struct winsize *winp);
int gap_shim_forkpty(int *amaster, char *name, const struct termios *termp, const struct winsize *winp);
#ifdef __cplusplus
}
#endif
struct winsize { unsigned short ws_row, ws_col, ws_xpixel, ws_ypixel; };
#define openpty gap_shim_openpty
#define forkpty gap_shim_forkpty
""")

w("spawn.h", common + """
typedef struct { int dummy; } posix_spawn_file_actions_t;
typedef struct { int dummy; } posix_spawnattr_t;
#define POSIX_SPAWN_SETPGROUP 0x01
#define POSIX_SPAWN_SETSIGDEF 0x02
#define POSIX_SPAWN_SETSIGMASK 0x04
#ifdef __cplusplus
extern "C" {
#endif
int gap_shim_posix_spawn(pid_t *pid, const char *path, const void *file_actions, const void *attrp, char *const argv[], char *const envp[]);
int gap_shim_posix_spawn_file_actions_init(void *actions);
int gap_shim_posix_spawn_file_actions_destroy(void *actions);
int gap_shim_posix_spawn_file_actions_addchdir_np(void *actions, const char *path);
int gap_shim_posix_spawn_file_actions_addopen(void *actions, int fd, const char *path, int oflag, mode_t mode);
int gap_shim_posix_spawn_file_actions_adddup2(void *actions, int fd, int newfd);
int gap_shim_posix_spawn_file_actions_addclose(void *actions, int fd);
#ifdef __cplusplus
}
#endif
#define posix_spawn gap_shim_posix_spawn
#define posix_spawn_file_actions_init gap_shim_posix_spawn_file_actions_init
#define posix_spawn_file_actions_destroy gap_shim_posix_spawn_file_actions_destroy
#define posix_spawn_file_actions_addchdir_np gap_shim_posix_spawn_file_actions_addchdir_np
#define posix_spawn_file_actions_addopen gap_shim_posix_spawn_file_actions_addopen
#define posix_spawn_file_actions_adddup2 gap_shim_posix_spawn_file_actions_adddup2
#define posix_spawn_file_actions_addclose gap_shim_posix_spawn_file_actions_addclose
""")

w("poll.h", common + """
struct pollfd { int fd; short events; short revents; };
#define POLLIN 1
#define POLLOUT 2
#define POLLERR 4
#define POLLHUP 8
#define POLLNVAL 16
#ifdef __cplusplus
extern "C" {
#endif
int gap_shim_poll(struct pollfd *fds, unsigned long nfds, int timeout);
#ifdef __cplusplus
}
#endif
#define poll gap_shim_poll
""")

w("sys/utsname.h", common + """
struct utsname {
    char sysname[64];
    char nodename[64];
    char release[64];
    char version[64];
    char machine[64];
};
#ifdef __cplusplus
extern "C" {
#endif
int gap_shim_uname(struct utsname *buf);
#ifdef __cplusplus
}
#endif
#define uname gap_shim_uname
""")

# extras into compat header
p = os.path.join(inc, "gap_msvc_compat.h")
t = open(p, encoding="ascii").read()
if "gap_shim_exp10" not in t:
    t += chr(10) + "#include <math.h>" + chr(10)
    t += "static __inline double gap_shim_exp10(double x) { return pow(10.0, x); }" + chr(10)
    t += "#define exp10 gap_shim_exp10" + chr(10)
    t += "#define _longjmp longjmp" + chr(10)
    t += "#define _setjmp setjmp" + chr(10)
    t += "#define __builtin_clz(x) ((int)(sizeof(unsigned int)*8 - 1 - _lzcnt_u32((unsigned int)(x))))" + chr(10)
    t += "#define __builtin_clzl(x) ((int)(sizeof(unsigned long)*8 - 1 - _lzcnt_u64((unsigned long long)(x))))" + chr(10)
    t += "#define __builtin_clzll(x) ((int)(sizeof(unsigned long long)*8 - 1 - _lzcnt_u64((unsigned long long)(x))))" + chr(10)
    open(p, "w", encoding="ascii", newline=chr(10)).write(t)
    print("compat header extended")
print("shim headers written")
