import faulthandler
faulthandler.enable()
from sage.all import *
print('start', flush=True)
from sage.rings.finite_rings.integer_mod_ring import Integers
n = next_prime(10**101)*next_prime(10**100)
print('n bits', n.nbits(), flush=True)
R = PolynomialRing(Integers(n), 'x')
print('R ok', R, flush=True)
