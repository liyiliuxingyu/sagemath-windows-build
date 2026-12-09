from sage.all import *
R = PolynomialRing(QQ, 'x', 2)
x = R.gens()
print('gcd2:', gcd(x[0], x[1]), flush=True)
