from sage.all import *
R = PolynomialRing(QQ, 'x', 3)
x = R.gens()
f = x[0] + x[1] - 2*x[1]*x[2]
print('scalar:', f/2, flush=True)
