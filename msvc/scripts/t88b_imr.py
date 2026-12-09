import faulthandler
faulthandler.enable()
from sage.all import *
print('start', flush=True)
p = random_prime(2**128)
print('p bits', p.nbits(), flush=True)
R = PolynomialRing(Zmod(p), 'x')
print('R ok', R, flush=True)
print('gen', R.gen(), flush=True)
