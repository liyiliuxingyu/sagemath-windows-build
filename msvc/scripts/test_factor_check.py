from sage.all import *
R.<x,y> = PolynomialRing(QQ)
g = 9*x^16-18*x^13*y^2-9*x^12*y^3+9*x^10*y^4-18*x^11*y^2+36*x^8*y^4+18*x^7*y^5-18*x^5*y^6+9*x^6*y^4-18*x^3*y^6-9*x^2*y^7+9*y^8
print("g =", g, flush=True)
prod = 9*(x^6-2*x^3*y^2-x^2*y^3+y^4)*(x^5-y^2)**2
print("expected product =", prod, flush=True)
print("equal:", g == prod, flush=True)
print("sage factor:", g.factor(), flush=True)
try:
    print("singular factorize:", singular('9*x^16-18*x^13*y^2-9*x^12*y^3+9*x^10*y^4-18*x^11*y^2+36*x^8*y^4+18*x^7*y^5-18*x^5*y^6+9*x^6*y^4-18*x^3*y^6-9*x^2*y^7+9*y^8').factorize(), flush=True)
except Exception as e:
    print("singular err", e, flush=True)
print("DONE", flush=True)
