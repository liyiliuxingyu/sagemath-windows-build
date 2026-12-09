import faulthandler
faulthandler.enable()
from sage.all import *
print("A", flush=True)
for p, name in [(2**61-1, "a"), (2**64+13, "b"), (2**128+51, "c")]:
    print("== p bits", p.bit_length(), flush=True)
    try:
        K = GF(p)
        print("GF(p) ok", flush=True)
        R = PolynomialRing(K, 'x')
        print("poly ring:", type(R.gen()).__name__, flush=True)
        F = GF(p**2, name, implementation='pari_ffelt')
        print("FFELT ok:", F, flush=True)
        print("gen:", F.gen(), flush=True)
    except Exception as e:
        print("EXC", type(e).__name__, str(e)[:200], flush=True)
print("DONE", flush=True)
