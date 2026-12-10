import os, glob, re
inc = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\include"

# Strip common guard lines and trailing guard from all shim headers
for p in glob.glob(os.path.join(inc, "**", "*.h"), recursive=True):
    if os.path.basename(p) == "gap_msvc_compat.h":
        continue
    t = open(p, encoding="ascii", errors="replace").read()
    t = t.replace("#ifndef GAP_MSVC_SHIM_\n#define GAP_MSVC_SHIM_\n", "")
    t = t.replace("\n#endif /* GAP_MSVC_SHIM_ */", "")
    open(p, "w", encoding="ascii", newline=chr(10)).write(t)
print("guards removed")

# add popen/pclose to unistd.h and shims.c
p = os.path.join(inc, "unistd.h")
t = open(p, encoding="ascii").read()
if "popen" not in t:
    t = t.replace("int mkstemp(char *);", "int mkstemp(char *);\nFILE *popen(const char *, const char *);\nint pclose(FILE *);")
    open(p, "w", encoding="ascii", newline=chr(10)).write(t)

p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\src\shims.c"
t = open(p, encoding="utf-8").read()
if "_popen" not in t:
    t += chr(10) + "FILE *popen(const char *cmd, const char *mode) { return _popen(cmd, mode); }" + chr(10) + "int pclose(FILE *f) { return _pclose(f); }" + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)

# patch saveload.c LoadStringA -> LoadStringGAP
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\src\saveload.c"
t = open(p, encoding="utf-8", errors="replace").read()
n = t.count("LoadStringA")
t2 = t.replace("LoadStringA", "LoadStringGAP")
if n:
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t2)
print("saveload LoadStringA renamed:", n)

# check for leftover guard macro usage
bad = []
for p in glob.glob(os.path.join(inc, "**", "*.h"), recursive=True):
    t = open(p, encoding="ascii", errors="replace").read()
    if "GAP_MSVC_SHIM_" in t:
        bad.append(os.path.basename(p))
print("leftover guard files:", bad)
