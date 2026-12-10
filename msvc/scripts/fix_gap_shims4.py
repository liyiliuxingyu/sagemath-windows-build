import os, re
inc = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\include"

# 1) compat header: pre-include winsock2/windows in right order
p = os.path.join(inc, "gap_msvc_compat.h")
t = open(p, encoding="ascii").read()
if "GAP_MSVC_PREWIN" not in t:
    t = ("#pragma once" + chr(10)
         + "#ifndef GAP_MSVC_PREWIN" + chr(10)
         + "#define GAP_MSVC_PREWIN 1" + chr(10)
         + "#include <winsock2.h>" + chr(10)
         + "#include <windows.h>" + chr(10)
         + "#endif" + chr(10)
         + t)
    open(p, "w", encoding="ascii", newline=chr(10)).write(t)
print("compat prewin added")

# 2) mode_t + pollfd guards
for name in ["spawn.h"]:
    p = os.path.join(inc, name)
    t = open(p, encoding="ascii").read()
    if "gap_mode_t" not in t:
        t = t.replace("typedef struct { int dummy; } posix_spawn_file_actions_t;",
                      "typedef unsigned short gap_mode_t;\ntypedef struct { int dummy; } posix_spawn_file_actions_t;")
        t = t.replace("mode_t mode", "gap_mode_t mode")
    open(p, "w", encoding="ascii", newline=chr(10)).write(t)

p = os.path.join(inc, "poll.h")
t = open(p, encoding="ascii").read()
t = t.replace("struct pollfd { int fd; short events; short revents; };",
              "#ifndef POLLRDNORM\nstruct pollfd { int fd; short events; short revents; };\n#endif")
open(p, "w", encoding="ascii", newline=chr(10)).write(t)

# 3) shims.c mode_t
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\src\shims.c"
t = open(p, encoding="utf-8").read()
t = t.replace("int posix_spawn_file_actions_addopen(void *a, int fd, const char *p, int of, mode_t m)",
              "int posix_spawn_file_actions_addopen(void *a, int fd, const char *p, int of, unsigned short m)")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)

# 4) rename GAP's LoadString function in saveload.c
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\src\saveload.c"
t = open(p, encoding="utf-8", errors="replace").read()
n = t.count("LoadString(")
t = t.replace("LoadString(", "GAP_LoadString(")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("renamed LoadString calls:", n)
