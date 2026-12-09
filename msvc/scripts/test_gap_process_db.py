from sage.all import libgap
cmds = [
    'dir := DirectoryCurrent();;',
    'f := OutputTextFile("D:/sn/singular-port/exec_dbg.txt", false);;',
    'r := Process(dir, "C:/Windows/System32/cmd.exe", InputTextNone(), f, ["/C", "echo hello"]);;',
    'CloseStream(f);;',
    'Print("process result: ", r, "\\n");',
]
for c in cmds:
    try:
        libgap.eval(c)
        print("OK:", c[:60], flush=True)
    except BaseException as e:
        print("ERR:", c[:60], "->", type(e).__name__, str(e)[:200], flush=True)
print("DONE", flush=True)
