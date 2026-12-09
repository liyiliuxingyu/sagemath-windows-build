import time
from sage.all import *
set_random_seed(31337)
p = random_prime(2**128)
print("p bits", p.nbits(), flush=True)
R = PolynomialRing(Zmod(p), 'x')
x = R.gen()
print("ring element class:", type(x).__name__, flush=True)
f = R.random_element(degree=5000)
print("f degree", f.degree(), flush=True)
t0 = time.time()
try:
    fr = f._pari_()
    print("pari poly ok", time.time()-t0, flush=True)
    t0 = time.time()
    fac = fr.factormod()
    print("factormod:", type(fac).__name__, "secs", round(time.time()-t0,2), flush=True)
    print("fac len", len(fac), flush=True)
    roots = []
    for term in fac:
        deg = term[0]
        if deg == 1:
            # find root: factor = x + c -> root = -c
            roots.append(term[1])
    print("roots raw:", roots[:4], flush=True)
except Exception as e:
    print("EXC", type(e).__name__, str(e)[:200], flush=True)
print("DONE", flush=True)
