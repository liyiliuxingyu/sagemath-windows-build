import time
from sage.all import *
R = PolynomialRing(QQ, 'x,y')
x, y = R.gens()
A = x**6 - 2*x**3*y**2 - x**2*y**3 + y**4
B = x**5 - y**2
target = 9*x**16-18*x**13*y**2-9*x**12*y**3+9*x**10*y**4-18*x**11*y**2+36*x**8*y**4+18*x**7*y**5-18*x**5*y**6+9*x**6*y**4-18*x**3*y**6-9*x**2*y**7+9*y**8
print("== repeat target 5x ==", flush=True)
for i in range(5):
    t0=time.time(); f = target.factor(); print(i, len(f), str(f)[:120], round(time.time()-t0,3), flush=True)
print("== A*B2 3x ==", flush=True)
for i in range(3):
    t0=time.time(); f = (A*B**2).factor(); print(i, len(f), str(f)[:120], round(time.time()-t0,3), flush=True)
print("== target after A*B2 ==", flush=True)
f = target.factor(); print(len(f), str(f)[:120], flush=True)
print("== target+? ==", flush=True)
print("target/A:", (target//9).factor(), flush=True)
print("DONE", flush=True)
