import ctypes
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
p2 = (x**2+y)*(y**2+x)

def nfac(f):
    return sum(m for fac, m in list(f) if not fac.is_constant())

def check(p):
    f = p.factor()
    return nfac(f) >= 2, str(f)[:70]

ok = 0
for i in range(20):
    good, s = check(target)
    ok += 1 if good else 0
print("target no-seed 20x ok:", ok, flush=True)

# seed sweep for p2
good_seeds = []
for seed in range(1, 201):
    factoryseed(seed)
    good, s = check(p2)
    if good:
        good_seeds.append(seed)
print("p2 good seeds 1..200:", good_seeds[:40], "... count:", len(good_seeds), flush=True)
if good_seeds:
    factoryseed(good_seeds[0])
    print("p2 with best seed:", check(p2), flush=True)
# target under same sweep quick: count seeds where target ok
tgt = 0
for seed in range(1, 51):
    factoryseed(seed)
    good, s = check(target)
    tgt += 1 if good else 0
print("target ok over seeds 1..50:", tgt, flush=True)
print("DONE", flush=True)
