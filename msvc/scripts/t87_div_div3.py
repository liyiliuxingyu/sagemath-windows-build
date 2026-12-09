from sage.all import *
R = PolynomialRing(QQ, 'x', 3)
x = R.gens()
f = x[0]*x[1]
g = x[1]
print('monomial:', f/g, flush=True)
