import faulthandler
faulthandler.enable()
from sage.all import *
print('start', flush=True)
p = next_prime(2**64)
print('p', p, 'bits', p.nbits(), flush=True)
k = FiniteField(p**2, implementation='pari')
print('k ok', k, flush=True)
