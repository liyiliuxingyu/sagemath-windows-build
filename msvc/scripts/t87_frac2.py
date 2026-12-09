from sage.all import *
R = PolynomialRing(QQ, 'x', 2)
x = R.gens()
h = x[0] / x[1]
print('simple frac', h, flush=True)
