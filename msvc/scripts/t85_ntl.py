import faulthandler, traceback
faulthandler.enable()
from sage.all import *
for p in [2**61-1, 2**64+13]:
    print("== p bits", p.bit_length(), flush=True)
    try:
        K = GF(p)
        print("GF ok", flush=True)
        R = PolynomialRing(K, 'x', implementation='NTL')
        print("NTL ring ok", R, flush=True)
        g = R.gen()
        print("gen ok", g, flush=True)
        print("factor", (g**2 + 1).factor(), flush=True)
    except Exception as e:
        print("EXC", type(e).__name__, str(e)[:200], flush=True)
        traceback.print_exc()
print("DONE", flush=True)
