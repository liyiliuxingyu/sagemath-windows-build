from sage.all import *
R = PolynomialRing(QQ, 'x,y')
x, y = R.gens()
g = 9*x**16 - 18*x**13*y**2 - 9*x**12*y**3 + 9*x**10*y**4 - 18*x**11*y**2 + 36*x**8*y**4 + 18*x**7*y**5 - 18*x**5*y**6 + 9*x**6*y**4 - 18*x**3*y**6 - 9*x**2*y**7 + 9*y**8
print("g =", g, flush=True)
prod = 9*(x**6 - 2*x**3*y**2 - x**2*y**3 + y**4)*(x**5 - y**2)**2
print("expected =", prod, flush=True)
print("equal:", g == prod, flush=True)
print("sage factor:", g.factor(), flush=True)
singular(389)
singular.ring(0, '(x,y)', 'dp')
f = singular('9*x^16-18*x^13*y^2-9*x^12*y^3+9*x^10*y^4-18*x^11*y^2+36*x^8*y^4+18*x^7*y^5-18*x^5*y^6+9*x^6*y^4-18*x^3*y^6-9*x^2*y^7+9*y^8')
print("singular factorize:", f.factorize(), flush=True)
print("DONE", flush=True)
