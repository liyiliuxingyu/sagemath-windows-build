from sage.all import libgap
tests = [
    'PathSystemProgram("cmd.exe");',
    'DirectoriesSystemPrograms();',
    'IsExecutableFile("C:/Windows/System32/cmd.exe");',
    'GAPInfo.DirectoriesPrograms;',
]
for t in tests:
    try:
        r = libgap.eval(t)
        print(t, "->", str(r)[:200], flush=True)
    except BaseException as e:
        print(t, "ERR", type(e).__name__, str(e)[:300], flush=True)
print("DONE", flush=True)
