import faulthandler
faulthandler.enable()
from sage.all import *
print("A", flush=True)
p = 2**128 + 51
print("p", p, flush=True)
try:
    F1 = GF(p)
    print("GF(p) ok", flush=True)
except Exception as e:
    print("GF(p) ERR", type(e).__name__, str(e)[:150], flush=True)
print("B: GF(p^2)", flush=True)
F = GF(p**2)
print("GF(p^2) ok", F, flush=True)
print("gen", F.gen(), flush=True)
print("DONE", flush=True)
