from sage.all import *
R = PolynomialRing(QQ, 'x', 2)
x = R.gens()
f = (x[0]+x[1])
g = (x[0]+x[1])
print('exact:', f/g, flush=True)
