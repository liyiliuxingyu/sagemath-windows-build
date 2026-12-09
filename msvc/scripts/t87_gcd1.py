from sage.all import *
R = PolynomialRing(QQ, 'x', 3)
x = R.gens()
f = x[0] + x[1] - 2*x[1]*x[2]
g = x[1] + x[2]
print('gcd:', gcd(f,g), flush=True)
