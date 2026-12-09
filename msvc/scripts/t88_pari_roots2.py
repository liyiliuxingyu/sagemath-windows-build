import time
from sage.all import *
set_random_seed(31337)
p = random_prime(2**128)
R = PolynomialRing(Zmod(p), 'x')
x = R.gen()
f = R.random_element(degree=5000)
print("f degree", f.degree(), flush=True)
t0 = time.time()
s = str(f)
print("str len", len(s), "secs", round(time.time()-t0,2), flush=True)
try:
    from sage.libs.pari import pari
    t0 = time.time()
    g = pari(s)
    print("pari parse secs", round(time.time()-t0,2), flush=True)
    t0 = time.time()
    fac = g.factormod(p)
    print("factormod secs", round(time.time()-t0,2), "len", len(fac), flush=True)
except Exception as e:
    print("EXC", type(e).__name__, str(e)[:200], flush=True)
print("DONE", flush=True)
