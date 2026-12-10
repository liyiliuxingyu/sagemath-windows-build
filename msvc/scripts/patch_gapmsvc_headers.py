import os

# 1) patch libgap-api.h in workdir src for MSVC stack frame
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\src\libgap-api.h"
t = open(p, encoding="utf-8", errors="replace").read()
if "_MSC_VER" not in t:
    marker = "#elif defined(USE_GASMAN)"
    idx = t.find(marker)
    assert idx > 0, "GASMAN branch not found"
    ins = """#elif defined(_MSC_VER)
// [local native-Windows patch] MSVC has no __builtin_frame_address
#include <intrin.h>
#define GAP_EnterStack()                                                     \
    do {                                                                     \
        GAP_ENTER_DEBUG_MESSAGE("EnterStack", __FILE__, __LINE__);           \
        GAP_EnterStack_((void *)_AddressOfReturnAddress());                  \
    } while (0)
"""
    t = t[:idx] + ins + t[idx:]
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("libgap-api.h patched")
else:
    print("already")

# 2) compat header for MSVC
hdr = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\include\gap_msvc_compat.h"
open(hdr, "w", encoding="ascii", newline=chr(10)).write(
    "#pragma once" + chr(10)
    + "#ifndef __attribute__" + chr(10) + "#define __attribute__(x)" + chr(10) + "#endif" + chr(10)
    + "#ifndef __builtin_expect" + chr(10) + "#define __builtin_expect(expr, val) (expr)" + chr(10) + "#endif" + chr(10)
    + "#ifndef __builtin_unreachable" + chr(10) + "#define __builtin_unreachable() __assume(0)" + chr(10) + "#endif" + chr(10)
    + "#ifndef __ORDER_LITTLE_ENDIAN__" + chr(10) + "#define __ORDER_LITTLE_ENDIAN__ 1234" + chr(10) + "#endif" + chr(10)
    + "#ifndef __ORDER_BIG_ENDIAN__" + chr(10) + "#define __ORDER_BIG_ENDIAN__ 4321" + chr(10) + "#endif" + chr(10)
    + "#ifndef __BYTE_ORDER__" + chr(10) + "#define __BYTE_ORDER__ __ORDER_LITTLE_ENDIAN__" + chr(10) + "#endif" + chr(10))
print("compat header written")
