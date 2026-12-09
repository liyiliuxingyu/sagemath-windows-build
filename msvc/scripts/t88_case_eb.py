import faulthandler
faulthandler.enable()
from sage.all import *
print('start', flush=True)
K = GF(101**2)
print('K', K, flush=True)
f = (K.gen()**100).minpoly_over(GF(101))
print('minpoly', f, flush=True)
