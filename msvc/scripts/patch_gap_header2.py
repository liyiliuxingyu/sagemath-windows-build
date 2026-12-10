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
print("old present:", old in t)
if old in t:
    t = t.replace(old, new, 1)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("patched OK")
else:
    # fallback: insert before the GASMAN #elif line
    marker = "#elif defined(USE_GASMAN)"
    idx = t.find(marker)
    print("marker idx:", idx)
    if idx > 0:
        ins = """#elif defined(_MSC_VER)
// [local native-Windows patch] MSVC has no __builtin_frame_address; use the
// _AddressOfReturnAddress intrinsic from <intrin.h> instead.
#include <intrin.h>
#define GAP_EnterStack()                                                     \
    do {                                                                     \
        GAP_ENTER_DEBUG_MESSAGE("EnterStack", __FILE__, __LINE__);           \
        GAP_EnterStack_((void *)_AddressOfReturnAddress());                  \
    } while (0)
"""
        t = t[:idx] + ins + t[idx:]
        open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
        print("inserted fallback")
