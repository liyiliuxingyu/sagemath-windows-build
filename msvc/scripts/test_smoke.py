import sage.all as sage
R = sage.PolynomialRing(sage.QQ, 'x,y')
x,y = R.gens()
I = R.ideal([x*y, x**2 - y])
print('smoke GB:', I.groebner_basis())
from sage.schemes.elliptic_curves.constructor import EllipticCurve
E = EllipticCurve([0, 0, 1, -1, 0])
print('smoke rank:', E.rank(), 'torsion:', E.torsion_order())
print('SMOKE OK')
