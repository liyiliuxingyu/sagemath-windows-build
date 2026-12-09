import time
from sage.all import *
R = PolynomialRing(QQ, 'x,y')
x, y = R.gens()
target = 9*x**16-18*x**13*y**2-9*x**12*y**3+9*x**10*y**4-18*x**11*y**2+36*x**8*y**4+18*x**7*y**5-18*x**5*y**6+9*x**6*y**4-18*x**3*y**6-9*x**2*y**7+9*y**8
AB2 = target // 9
def good(f, n):
    return len(f) == n
ok = 0; N = 40; t0 = time.time()
for i in range(N):
    f = target.factor()
    if len(f) == 2: ok += 1
print("target len==2 success %d/%d in %.2fs" % (ok, N, time.time()-t0), flush=True)
ok2 = 0
for i in range(40):
    f = AB2.factor()
    if len(f) == 2: ok2 += 1
print("AB2 len==2 success %d/40" % ok2, flush=True)
print("sample target factors:", [str(f) for f in []], flush=True)
print("DONE", flush=True)
