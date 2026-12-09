import faulthandler
faulthandler.enable()
from sage.all import *
F = GF(4)
g = F.gen(); e = F(1)
m = matrix(F, [[e, g], [F(0), e]])
print("type:", type(m), flush=True)
for name, fn in [
    ("rank", lambda: m.rank()),
    ("echelon_form", lambda: m.echelon_form()),
    ("det", lambda: m.det()),
    ("right_kernel", lambda: m.right_kernel()),
    ("left_kernel", lambda: m.left_kernel()),
]:
    print("TRY", name, flush=True)
    try:
        r = fn()
        print("OK", name, r, flush=True)
    except Exception as ex:
        print("ERR", name, type(ex).__name__, str(ex)[:100], flush=True)
print("ALL DONE", flush=True)
