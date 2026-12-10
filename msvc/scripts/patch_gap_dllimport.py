import os, re

src = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\src"

# 1) remove the global 'extern' macro from the pyd compat header
compat = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\gap_msvc_compat.h"
t = open(compat, encoding="utf-8").read()
t = t.replace("#define extern extern __declspec(dllimport)\n", "")
open(compat, "w", encoding="utf-8", newline="\n").write(t)
print("extern macro removed from compat header")

# 2) add GAP_DATA_EXTERN macro to common.h
common = os.path.join(src, "common.h")
t = open(common, encoding="utf-8", errors="replace").read()
if "GAP_DATA_EXTERN" not in t:
    marker = "#ifndef EXPORT_INLINE"
    add = """// [local native-Windows port] Data symbols exported from libgap.dll must be
// imported with __declspec(dllimport) by Sage extension modules; otherwise
// MSVC resolves them through a local thunk and the value read is garbage.
#if defined(GAP_USE_DLL_IMPORTS) && defined(_MSC_VER)
#define GAP_DATA_EXTERN __declspec(dllimport)
#else
#define GAP_DATA_EXTERN
#endif


"""
    t = t.replace(marker, add + marker, 1)
    open(common, "w", encoding="utf-8", newline="\n").write(t)
    print("GAP_DATA_EXTERN added to common.h")

# 3) patch data declarations in GAP headers
files = ["lists.h", "objects.h", "records.h", "stringobj.h", "stats.h",
         "calls.h", "permutat.h", "gasman.h"]
names = ["InfoBags", "ObjsChar", "ITERATOR", "IS_DONE_ITER", "NEXT_ITER",
         "STD_ITER", "IdentityPerm", "PrintObjOper", "CallFuncListOper",
         "ExecStatFuncs", "IntrExecStatFuncs"]
changed = 0
for fn in files:
    p = os.path.join(src, fn)
    lines = open(p, encoding="utf-8", errors="replace").read().split("\n")
    out = []
    for ln in lines:
        stripped = ln.lstrip()
        if stripped.startswith("extern ") and "GAP_DATA_EXTERN" not in ln:
            is_data = "Funcs[" in ln or "Funcs [" in ln
            if not is_data:
                for nm in names:
                    if re.search(r"\b" + nm + r"\b", ln):
                        is_data = True
                        break
            if is_data:
                idx = ln.index("extern ") + len("extern ")
                ln = ln[:idx] + "GAP_DATA_EXTERN " + ln[idx:]
                changed += 1
        out.append(ln)
    open(p, "w", encoding="utf-8", newline="\n").write("\n".join(out))
print("patched data declarations:", changed)

# 4) copy all headers into the include tree used by the Sage build
inc = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\include\gap"
n = 0
for fn in os.listdir(src):
    if fn.endswith(".h"):
        import shutil
        shutil.copyfile(os.path.join(src, fn), os.path.join(inc, fn))
        n += 1
print("copied headers to include tree:", n)
