import time
from sage.all import *
R = PolynomialRing(QQ, 'x,y')
x, y = R.gens()
target = 9*x**16-18*x**13*y**2-9*x**12*y**3+9*x**10*y**4-18*x**11*y**2+36*x**8*y**4+18*x**7*y**5-18*x**5*y**6+9*x**6*y**4-18*x**3*y**6-9*x**2*y**7+9*y**8
AB2 = target // 9
print("== target 10x ==", flush=True)
ok = 0; t0 = time.time()
for i in range(10):
    f = target.factor()
    good = ("x^5" in str(f)) or ("x^5" in str(f)) or (len(f) == 2)
    ok += 1 if "x^5" in str(f) else 0
    print(i, len(f), str(f)[:130], flush=True)
print("correct-by-str:", ok, "/10", "total secs", round(time.time()-t0,2), flush=True)
print("== AB2 5x ==", flush=True)
ok2 = 0
for i in range(5):
    f = AB2.factor()
    ok2 += 1 if ("x^5" in str(f)) else 0
    print(i, len(f), str(f)[:130], flush=True)
print("AB2 correct:", ok2, "/5", flush=True)
print("DONE", flush=True)
