
from sage.all import *
from sage.features.msolve import msolve as msolve_feature
print("feature:", msolve_feature().is_present(), msolve_feature().is_functional())
from sage.rings.polynomial.msolve import groebner_basis_degrevlex

R = PolynomialRing(GF(101), 3, order='lex', names=('a','b','c'))
a, b, c = R.gens()
I = Ideal([a + 2*b + 2*c - 1, a**2 + 2*b**2 + 2*c**2 - a, 2*a*b + 2*b*c + 2*c*a - b])
gb = groebner_basis_degrevlex(I)
print("gb degrevlex GF(101):", gb)

R2 = PolynomialRing(QQ, 2, names=('x','y'))
x, y = R2.gens()
I2 = Ideal([x*y - 1, (x-2)**2 + (y-1)**2 - 1])
print("gb QQ:", I2.groebner_basis(algorithm='msolve', proof=False))

p = 536870909
R3 = PolynomialRing(GF(p), 2, order='lex', names=('x','y'))
x, y = R3.gens()
I3 = Ideal([ x*y - 1, (x-2)**2 + (y-1)**2 - 1])
v = I3.variety(algorithm='msolve', proof=False)
print("variety GF(p):", sorted(v, key=lambda d: str(sorted(d.items()))))

v2 = I2.variety(QQ, algorithm='msolve', proof=False)
print("variety QQ:", sorted(v2, key=lambda d: str(sorted(d.items()))))

v3 = I2.variety(RR, algorithm='msolve', proof=False)
print("variety RR:", sorted(v3, key=lambda d: str(sorted(d.items()))))
print("OK")
