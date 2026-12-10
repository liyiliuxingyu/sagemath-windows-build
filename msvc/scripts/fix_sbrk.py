import re
# config.h enable HAVE_SBRK
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\build\config.h"
t = open(p, encoding="utf-8", errors="replace").read()
t = t.replace("/* #undef HAVE_SBRK */", "#define HAVE_SBRK 1")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("HAVE_SBRK enabled")

# shims.c: real sbrk based on VirtualAlloc
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\src\shims.c"
t = open(p, encoding="utf-8").read()
old = "void *sbrk(long inc) { (void)inc; return (void *)-1; }"
new = '''static char *gap_sbrk_base = NULL;
static SIZE_T gap_sbrk_used = 0;
static SIZE_T gap_sbrk_reserved = 0;

void *sbrk(long inc)
{
    if (!gap_sbrk_base) {
        gap_sbrk_reserved = (SIZE_T)4 * 1024 * 1024 * 1024;
        gap_sbrk_base = (char *)VirtualAlloc(NULL, gap_sbrk_reserved,
                                             MEM_RESERVE, PAGE_NOACCESS);
        if (!gap_sbrk_base) return (void *)-1;
    }
    if (inc <= 0) return (void *)(gap_sbrk_base + gap_sbrk_used);
    if ((SIZE_T)inc > gap_sbrk_reserved - gap_sbrk_used) return (void *)-1;
    {
        char *addr = gap_sbrk_base + gap_sbrk_used;
        SIZE_T commit = ((SIZE_T)inc + 65535u) & ~(SIZE_T)65535u;
        if (!VirtualAlloc(addr, commit, MEM_COMMIT, PAGE_READWRITE))
            return (void *)-1;
        gap_sbrk_used += (SIZE_T)inc;
        return addr;
    }
}'''
if old in t:
    t = t.replace(old, new, 1)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("sbrk implemented")
else:
    print("sbrk stub not found")
