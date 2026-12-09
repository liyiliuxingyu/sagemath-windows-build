import faulthandler
faulthandler.enable()
from sage.all import *
K = GF(101**2, 'a', implementation='givaro')
z = K.gen()
print('K', K, flush=True)
m = z.minpoly_over(GF(101))
print('m', m, flush=True)
