import faulthandler; faulthandler.enable()
print('t0', flush=True)
from sage.rings.rational_field import QQ
from sage.rings.polynomial.polynomial_ring_constructor import PolynomialRing
print('t1', flush=True)
R = PolynomialRing(QQ, 3, 'x')
print('QQ multivariate OK:', R, flush=True)
from sage.rings.qqbar import QQbar
print('t2 qqbar imported', flush=True)
try:
    S = PolynomialRing(QQbar, 2, 'y')
    print('QQbar multivariate OK:', S, flush=True)
except Exception as e:
    print('QQbar raised:', type(e).__name__, e, flush=True)
print('DONE', flush=True)
