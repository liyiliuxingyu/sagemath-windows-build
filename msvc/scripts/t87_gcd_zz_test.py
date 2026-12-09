from sage.all import *
# ZZ multivariate gcd
R = PolynomialRing(ZZ, 'x', 3)
x = R.gens()
f = 2*(x[0]+x[1])
g = 3*(x[0]+x[1])
print("gcd ZZ:", f.gcd(g), flush=True)
# ZZ fraction field normalization (previously aborted)
K = Frac(ZZ['x,y,z'])
a = (x[0]+1)*(x[0]+x[1])/(x[2]-3)
print("ZZ frac:", a, flush=True)
# QQ cases
RQ = PolynomialRing(QQ, 'x', 3)
y = RQ.gens()
print("gcd QQ:", (y[0]+y[1]-2*y[1]*y[2]).gcd(y[1]+y[2]), flush=True)
print("QQ frac:", (y[0]+y[1]-2*y[1]*y[2])/(y[1]+y[2]), flush=True)
# gcd normalization checks
print("gcd 2x,4x:", R(2*x[0]).gcd(R(4*x[0])), flush=True)
print("DONE", flush=True)
