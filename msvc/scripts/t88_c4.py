import faulthandler
faulthandler.enable()
from sage.all import *
print('start', flush=True)
for n in [10, 2**40, 10**18, next_prime(10**101)*next_prime(10**100)]:
    print('n bits', Integer(n).nbits(), flush=True)
    R = PolynomialRing(Zmod(n), 'x')
    print('R', R, 'gen', R.gen(), flush=True)
