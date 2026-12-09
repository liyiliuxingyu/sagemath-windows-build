import faulthandler
faulthandler.enable()
from sage.libs.gap.libgap import libgap
libgap.LoadPackage("Gauss")
print("C function test", flush=True)
r = libgap.eval('SYMMETRIC_DIFFERENCE_OF_ORDERED_SETS_OF_SMALL_INTEGERS([1,3,5],[2,3,4])')
print("result:", r, flush=True)
print("AddRow test", flush=True)
try:
    r2 = libgap.eval('AddRow([1,3],[2,3])')
    print("AddRow:", r2, flush=True)
except Exception as e:
    print("AddRow EXC", type(e).__name__, str(e)[:200], flush=True)
print("DONE", flush=True)
