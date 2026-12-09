import time
from sage.all import *
print("== trivial ==", flush=True)
t0 = time.time()
R = PolynomialRing(QQ, 'x,y')
x, y = R.gens()
print((x**2-y**2).factor(), "secs", round(time.time()-t0,2), flush=True)
t0 = time.time()
A = x**6 - 2*x**3*y**2 - x**2*y**3 + y**4
B = x**5 - y**2
print("A*B2:", (A*B**2).factor(), "secs", round(time.time()-t0,2), flush=True)
t0 = time.time()
g = 9*x**16-18*x**13*y**2-9*x**12*y**3+9*x**10*y**4-18*x**11*y**2+36*x**8*y**4+18*x**7*y**5-18*x**5*y**6+9*x**6*y**4-18*x**3*y**6-9*x**2*y**7+9*y**8
print("target:", g.factor(), "secs", round(time.time()-t0,2), flush=True)
print("== singular interface ==", flush=True)
singular.ring(0, '(x,y)', 'dp')
f = singular('9*x^16-18*x^13*y^2-9*x^12*y^3+9*x^10*y^4-18*x^11*y^2+36*x^8*y^4+18*x^7*y^5-18*x^5*y^6+9*x^6*y^4-18*x^3*y^6-9*x^2*y^7+9*y^8')
t0 = time.time()
print("factorize:", f.factorize(), "secs", round(time.time()-t0,2), flush=True)
print("DONE", flush=True)
