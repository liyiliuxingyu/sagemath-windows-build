import os, re, shutil

base = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\src"

def rd(p):
    with open(p, encoding="utf-8", errors="replace") as f:
        return f.read()

def wr(p, t):
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(t)

def rep(p, pairs):
    t = rd(p)
    for old, new in pairs:
        n = t.count(old)
        t = t.replace(old, new)
        print(os.path.basename(p), "replaced", n, "x", repr(old.splitlines()[0][:60]) if old else "''")
    wr(p, t)

# 1) plist.c: drop debug lines
p = os.path.join(base, "plist.c")
t = rd(p)
lines = [ln for ln in t.split("\n") if "[DBG-ELM" not in ln]
wr(p, "\n".join(lines))
print("plist.c lines:", len(t.split("\n")), "->", len(lines))

# 2) opers.cc
p = os.path.join(base, "opers.cc")
rep(p, [
 ('''    fprintf(stderr, "[DBG-TRUES-ENTRY] flags=%p cached=%p block0=%p", (void *)flags,
            (void *)TRUES_FLAGS(flags), (void *)((UInt *)BLOCKS_FLAGS(flags))[0]);
    fputc(10, stderr);
''', ""),
 ('''    if (n == 0) {
        fprintf(stderr, "[DBG-TRUES] nrb=%u len=%u ptr=%p b0=%p b1=%p", (unsigned)nrb,
                (unsigned)LEN_FLAGS(flags), (void *)ptr,
                nrb > 0 ? (void *)ptr[0] : (void *)0,
                nrb > 1 ? (void *)ptr[1] : (void *)0);
        fputc(10, stderr);
    }

''', ""),
 ('''    fprintf(stderr, "[DBG-NEWFILTER] flag1=%d flags=%p b0=%p trues=%p", (int)flag1, (void *)flags,
            (void *)((UInt *)BLOCKS_FLAGS(flags))[0], (void *)TRUES_FLAGS(flags));
    fputc(10, stderr);
''', ""),
])

# 3) error.c
p = os.path.join(base, "error.c")
rep(p, [
 ('''#include <stdio.h>  // for fprintf

__declspec(dllimport) void *__stdcall GetModuleHandleA(const char *lpModuleName);


static Obj ErrorInner;''', '''#include <stdio.h>  // for fprintf


static Obj ErrorInner;'''),
 ('''void ErrorMayQuit(const Char * msg, Int arg1, Int arg2)
{
    fprintf(stderr, "[DBG-ERR] msg=%s caller=%p base=%p\\n", msg,
            __builtin_return_address(0), (void *)GetModuleHandleA(0));
    {
    Obj LateMsg = MakeString("type 'quit;' to quit to outer loop");
    CallErrorInner(msg, arg1, arg2, 0, 0, 0, LateMsg);
    Panic("ErrorMayQuit must not return");
    }
}''', '''void ErrorMayQuit(const Char * msg, Int arg1, Int arg2)
{
    Obj LateMsg = MakeString("type 'quit;' to quit to outer loop");
    CallErrorInner(msg, arg1, arg2, 0, 0, 0, LateMsg);
    Panic("ErrorMayQuit must not return");
}'''),
])

# 4) funcs.c
p = os.path.join(base, "funcs.c")
rep(p, [
 ('''        fprintf(stderr, "[DBG-RECUR] depth=%ld func=%s", (long)recursionDepth,
                CSTR_STRING(NAME_FUNC(CURR_FUNC())));
        fputc(10, stderr);
        {
            Obj lv = STATE(CurrLVars);
            for (int i = 0; i < 25 && lv && !IsBottomLVars(lv); i++) {
                Obj f = FUNC_LVARS(lv);
                if (NAME_FUNC(f) && TNUM_OBJ(NAME_FUNC(f)) == T_STRING) {
                    fprintf(stderr, "  [%d] %s", i, CSTR_STRING(NAME_FUNC(f)));
                } else {
                    fprintf(stderr, "  [%d] <?>", i);
                }
                fputc(10, stderr);
                lv = ENVI_FUNC(f);
            }
        }
''', ""),
 ("    RecursionTrapInterval = 0;  // [DBG] temporarily disable recursion trap",
  "    RecursionTrapInterval = 5000;"),
])

# 5) gap.c: drop debug lines
p = os.path.join(base, "gap.c")
t = rd(p)
lines = [ln for ln in t.split("\n") if "[DBG-INIT]" not in ln]
wr(p, "\n".join(lines))
print("gap.c lines:", len(t.split("\n")), "->", len(lines))

# 6) main.c: remove GAP_USE_LIBGAP_API test mode
p = os.path.join(base, "main.c")
rep(p, [
 ('''typedef void (*GAP_CallbackFunc)(void);
extern void GAP_Initialize(int argc, char **argv,
                           GAP_CallbackFunc markBagsCallback,
                           GAP_CallbackFunc errorCallback, int handleSignals);

int main(int argc, const char * argv[])
{
    InstallBacktraceHandlers();
    SetupInitialGapRoot(argv[0]);

    if (getenv("GAP_USE_LIBGAP_API")) {
        char *args[] = {"sage", "-A", "-l",
                        "D:/sn/winports/gap/runtime/opt/gap-4.16.1",
                        "-m", "64m", "-q", "-E", "--nointeract",
                        "-x", "4096",
                        "D:/sn/sage-10.10/src/sage/libs/gap/sage.gaprc", 0};
        fprintf(stderr, "[MAIN] calling GAP_Initialize directly\\n");
        GAP_Initialize(12, args, 0, 0, 1);
        fprintf(stderr, "[MAIN] GAP_Initialize returned\\n");
        return 0;
    }

#ifdef HPCGAP''', '''int main(int argc, const char * argv[])
{
    InstallBacktraceHandlers();
    SetupInitialGapRoot(argv[0]);

#ifdef HPCGAP'''),
])

# 7) libgap-api.c: drop debug lines
p = os.path.join(base, "libgap-api.c")
t = rd(p)
lines = [ln for ln in t.split("\n") if "[DBG-LIBGAP]" not in ln]
wr(p, "\n".join(lines))
print("libgap-api.c lines:", len(t.split("\n")), "->", len(lines))

# 8) GAP library type.g restore
g = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\runtime\opt\gap-4.16.1\lib\type.g"
bak = g + ".orig"
if os.path.exists(bak):
    shutil.copy(bak, g)
    print("type.g restored from type.g.orig")
else:
    print("WARNING: type.g.orig missing")

# verify no debug markers remain in our sources
import glob
for f in glob.glob(os.path.join(base, "*.c")) + glob.glob(os.path.join(base, "*.cc")) + glob.glob(os.path.join(base, "*.h")):
    t = rd(f)
    for marker in ("[DBG-", "GAP_USE_LIBGAP_API"):
        if marker in t:
            print("STILL PRESENT", marker, "in", os.path.basename(f))
print("cleanup done")
