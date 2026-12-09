import faulthandler
faulthandler.enable()
from sage.all import libgap
print("libgap ok", flush=True)
print("A: eval undefined variable", flush=True)
try:
    libgap.eval("undefined_xyz_123")
    print("A: no exception!", flush=True)
except BaseException as e:
    print("A raised:", type(e).__name__, str(e)[:200], flush=True)
print("B: eval valid after error", flush=True)
print("B:", libgap.eval("1+1"), flush=True)
print("C: undefined attr", flush=True)
x = libgap(123)
try:
    x.Foo
except BaseException as e:
    print("C raised:", type(e).__name__, str(e)[:200], flush=True)
print("DONE", flush=True)
