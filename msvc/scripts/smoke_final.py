import sage.all as sage
from sage.rings.rational_field import QQ
print('rational:', (QQ(2)/3).n(10))
R = sage.PolynomialRing(QQ, 'x,y')
x,y = R.gens()
print('GB:', R.ideal([x**2+y**2-1, x*y-1]).groebner_basis())
E = sage.EllipticCurve([0,0,1,-1,0])
print('E:', E.conductor(), E.rank())
print('SMOKE OK')
