import faulthandler; faulthandler.enable()
print('E0', flush=True)
from sage.rings.all import QQ
from sage.schemes.elliptic_curves.constructor import EllipticCurve
print('E1 imports ok', flush=True)
E = EllipticCurve([0, 0, 1, -1, 0])
print('E2 curve:', E, flush=True)
print('E3 conductor:', E.conductor(), flush=True)
print('E4 torsion:', E.torsion_points(), flush=True)
print('E6 division poly deg2:', E.division_polynomial(2), flush=True)
print('E7 isogenies deg2:', E.isogenies_prime_degree(2), flush=True)
print('E9 ap:', [E.ap(p) for p in [2,3,5,7]], flush=True)
print('E10 OK', flush=True)
