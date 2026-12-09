import faulthandler; faulthandler.enable()
print('P0', flush=True)
from sage.rings.finite_rings.finite_field_constructor import GF
from sage.rings.polynomial.polynomial_ring_constructor import PolynomialRing
F2 = GF(2)
print('P1 GF2 ok', flush=True)
R = PolynomialRing(F2, 'x')
print('P2 ring ok', flush=True)
x = R.gen()
print('P3 gen ok:', x, flush=True)
print('P4 poly:', x**2 + x + 1, flush=True)
