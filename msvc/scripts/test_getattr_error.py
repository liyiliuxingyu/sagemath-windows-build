import faulthandler
faulthandler.enable()
from sage.all import libgap
print("libgap ok", flush=True)
x = libgap(123)
print("x ok", flush=True)
print("hasattr _rich_repr_:", flush=True)
try:
    hasattr(x, "_rich_repr_")
    print("hasattr done", flush=True)
except BaseException as e:
    print("hasattr raised:", type(e).__name__, e, flush=True)
print("eval undefined variable:", flush=True)
try:
    libgap.eval("undefined_xyz_123")
except BaseException as e:
    print("undefined raised:", type(e).__name__, e, flush=True)
print("attribute access:", flush=True)
try:
    x._nonexistent_attr
except BaseException as e:
    print("attr raised:", type(e).__name__, e, flush=True)
print("DONE", flush=True)
