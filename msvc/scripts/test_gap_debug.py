import os, sys
import sage.interfaces.expect as ex
print("cwd:", os.getcwd(), flush=True)
print("PATH head:", os.environ.get("PATH", "")[:200], flush=True)

orig_init = ex.WindowsSpawn.__init__
def init(self, *a, **k):
    print("SPAWN cmd:", (a[0] if a else k.get("command")), flush=True)
    print("SPAWN env PATH:", str((k.get("env") or {}).get("PATH"))[:200], flush=True)
    print("SPAWN quit_string:", k.get("quit_string"), flush=True)
    return orig_init(self, *a, **k)
ex.WindowsSpawn.__init__ = init

orig_read = ex.WindowsSpawn.read_nonblocking
def read(self, *a, **k):
    try:
        return orig_read(self, *a, **k)
    except BaseException as e:
        print("READ_EXC:", type(e).__name__, str(e)[:120], flush=True)
        raise
ex.WindowsSpawn.read_nonblocking = read

from sage.interfaces.gap import gap
print("about to call gap", flush=True)
try:
    r = gap("1+1")
    print("GAP RESULT:", r, flush=True)
except BaseException as e:
    print("GAP CALL FAILED:", type(e).__name__, str(e)[:300], flush=True)
print("DONE", flush=True)
