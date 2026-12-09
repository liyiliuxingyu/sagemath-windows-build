import faulthandler
faulthandler.enable()
from sage.all import *
print('start', flush=True)
R = PolynomialRing(GF(101), 'x')
print('R', R, 'gen', R.gen(), flush=True)
