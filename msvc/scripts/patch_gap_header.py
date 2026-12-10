p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\include\gap\libgap-api.h"
t = open(p, encoding="utf-8", errors="replace").read()
old = """#elif defined(USE_GASMAN)
#error GASMAN requires a way to get the current stack frame base address     \
       for the GAP_EnterStack() macro; normally this uses the                \
       __builtin_frame_address GNU extension so if this is not available     \
       it is necessary to provide your own implementation here.
"""
new = """#elif defined(_MSC_VER)
// [local native-Windows patch] MSVC has no __builtin_frame_address; use the
// _AddressOfReturnAddress intrinsic from <intrin.h> instead.
#include <intrin.h>
#define GAP_EnterStack()                                                     \
    do {                                                                     \
        GAP_ENTER_DEBUG_MESSAGE("EnterStack", __FILE__, __LINE__);           \
        GAP_EnterStack_((void *)_AddressOfReturnAddress());                  \
    } while (0)
#elif defined(USE_GASMAN)
#error GASMAN requires a way to get the current stack frame base address     \
       for the GAP_EnterStack() macro; normally this uses the                \
       __builtin_frame_address GNU extension so if this is not available     \
       it is necessary to provide your own implementation here.
"""
if "local native-Windows patch] MSVC has no __builtin_frame_address" not in t:
    assert old in t, "GASMAN branch not found"
    t = t.replace(old, new, 1)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("libgap-api.h patched for MSVC")
else:
    print("already")

# compat header for GCC extensions used by GAP headers under MSVC
hdr = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\gap_msvc_compat.h"
open(hdr, "w", encoding="ascii", newline=chr(10)).write(
    "/* [local native-Windows patch] MSVC compatibility for GAP headers. */" + chr(10)
    + "#pragma once" + chr(10)
    + "#ifndef __attribute__" + chr(10)
    + "#define __attribute__(x)" + chr(10)
    + "#endif" + chr(10)
    + "#ifndef __builtin_expect" + chr(10)
    + "#define __builtin_expect(expr, val) (expr)" + chr(10)
    + "#endif" + chr(10)
    + "#ifndef __builtin_unreachable" + chr(10)
    + "#define __builtin_unreachable() __assume(0)" + chr(10)
    + "#endif" + chr(10))
print("compat header written")
