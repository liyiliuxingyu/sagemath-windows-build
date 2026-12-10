import os, re
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\include\gap_msvc_compat.h"
t = open(p, encoding="ascii").read()
# remove existing builtin fallback defines
t = re.sub(r"#define __builtin_clz\(x\).*\n", "", t)
t = re.sub(r"#define __builtin_clzl\(x\).*\n", "", t)
t = re.sub(r"#define __builtin_clzll\(x\).*\n", "", t)
# add clang-guarded fallback
if "__builtin_clz" not in t:
    t += chr(10) + """#ifndef __clang__
#include <intrin.h>
#define __builtin_clz(x) ((int)(sizeof(unsigned int) * 8 - 1 - _lzcnt_u32((unsigned int)(x))))
#define __builtin_clzl(x) ((int)(sizeof(unsigned long) * 8 - 1 - _lzcnt_u64((unsigned long long)(x))))
#define __builtin_clzll(x) ((int)(sizeof(unsigned long long) * 8 - 1 - _lzcnt_u64((unsigned long long)(x))))
#endif
"""
open(p, "w", encoding="ascii", newline=chr(10)).write(t)
print("compat builtins fixed")
