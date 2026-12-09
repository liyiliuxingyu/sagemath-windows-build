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

polys = [
    A*B**2,
    9*A*B**2,
    (x+1)*(y+1),
    (x**2+y)*(y**2+x),
    (x**3+2*y)*(x*y+3)*(x+y),
    (x**2-y**2)*(x**2+y**2+1),
    (x*y-1)*(x+y+1)**2,
    (x**4+1)*(y**3-2),
    (x+y)*(x-y)*(x+2*y)*(x-3*y),
    (x**2+x+1)*(y**2+y+1)*(x+y),
]

def nfac(f):
    return sum(m for fac, m in list(f) if not fac.is_constant())

def check(p):
    try:
        f = p.factor()
    except Exception as e:
        return False, "EXC " + str(e)[:60]
    return nfac(f) >= 2, str(f)[:70]

def run(label, n=3):
    ok = 0; total = 0; details = []
    for rep in range(n):
        for p in polys:
            total += 1
            good, s = check(p)
            ok += 1 if good else 0
            if not good and len(details) < 3:
                details.append(s)
    print("%s: %d/%d ok" % (label, ok, total), flush=True)
    for d in details:
        print("   fail sample:", d, flush=True)

run("no-seed", n=2)
factoryseed(1)
run("after factoryseed(1) once", n=3)
for p in polys:
    factoryseed(1); s1 = str(p.factor())
    factoryseed(1); s2 = str(p.factor())
    print("det", s1 == s2, s1[:60], flush=True)
print("DONE", flush=True)
