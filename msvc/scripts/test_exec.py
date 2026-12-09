import faulthandler
faulthandler.enable()
from sage.all import libgap
print("libgap ok", flush=True)
print("Exec:", libgap.eval("Exec"), flush=True)
try:
    r = libgap.eval("Exec(\"echo hello\");")
    print("Exec result:", r, flush=True)
except BaseException as e:
    print("Exec raised:", type(e).__name__, str(e)[:200], flush=True)
print("DONE", flush=True)
