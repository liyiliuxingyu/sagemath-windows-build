import faulthandler
faulthandler.enable()
from sage.all import *
print('start', flush=True)
K = GF(11**2, 'a', implementation='givaro')
print('K', K, type(K).__name__, flush=True)
R = PolynomialRing(K, 'x')
print('R', R, 'gen', R.gen(), flush=True)
