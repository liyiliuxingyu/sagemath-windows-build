from sage.all import *
R1 = singular.ring(0, '(x,y)', 'dp')
f = singular('9*x^16-18*x^13*y^2-9*x^12*y^3+9*x^10*y^4-18*x^11*y^2+36*x^8*y^4+18*x^7*y^5-18*x^5*y^6+9*x^6*y^4-18*x^3*y^6-9*x^2*y^7+9*y^8')
print("f =", f, flush=True)
F = f.factorize()
print("FACTORIZE =", F, flush=True)
# Sage polynomial factor
R = PolynomialRing(QQ, 'x,y')
x, y = R.gens()
g = 9*x**16-18*x**13*y**2-9*x**12*y**3+9*x**10*y**4-18*x**11*y**2+36*x**8*y**4+18*x**7*y**5-18*x**5*y**6+9*x**6*y**4-18*x**3*y**6-9*x**2*y**7+9*y**8
print("SAGE FACTOR =", g.factor(), flush=True)
print("DONE", flush=True)
