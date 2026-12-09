import ctypes, time
from sage.all import *

lib = ctypes.CDLL("libSingular.dll")
factoryseed = getattr(lib, "?factoryseed@@YAXH@Z")
factoryseed.argtypes = [ctypes.c_int]
factoryseed.restype = None

R = PolynomialRing(QQ, 'x,y')
x, y = R.gens()
A = x**6 - 2*x**3*y**2 - x**2*y**3 + y**4
B = x**5 - y**2
target = A*B**2
target9 = 9*target

def good(f, poly):
    s = str(f)
    # correct if a nontrivial proper factor appears besides the input itself
    return len(f) >= 2 and ("x^5" in s or "x^6 - 2*x^3" in s)

# per-seed determinism + success for target
print("seed sweep for target A*B^2:", flush=True)
good_seeds = []
for seed in range(1, 61):
    factoryseed(seed)
    f1 = target.factor()
    factoryseed(seed)
    f2 = target.factor()
    ok = good(f1, target)
    det = str(f1) == str(f2)
    if ok:
        good_seeds.append(seed)
    if seed <= 12:
        print("seed", seed, "ok", ok, "det", det, str(f1)[:80], flush=True)
print("good seeds 1..60:", good_seeds, flush=True)

# random reducible polynomials: how often does a single seed succeed, and the best seed list?
import random
random.seed(0)
polys = []
for i in range(12):
    c = R.random_element(degree=2)
    d = R.random_element(degree=2)
    e = R.random_element(degree=2)
    polys.append(c*d*e)
res = {s: 0 for s in range(1, 61)}
for s in range(1, 61):
    cnt = 0
    for p in polys:
        if p.is_constant() or p.degree() < 2:
            continue
        factoryseed(s)
        f = p.factor()
        if len(f) >= 2:
            cnt += 1
    res[s] = cnt
best = sorted(res.items(), key=lambda kv: -kv[1])[:10]
print("best seeds for randomreducible (out of %d):" % len(polys), best, flush=True)
print("DONE", flush=True)
