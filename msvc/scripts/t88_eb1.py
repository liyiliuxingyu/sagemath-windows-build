import faulthandler
faulthandler.enable()
from sage.all import *
K = GF(101**2)
z = K.gen()
print('z', z, type(z).__name__, flush=True)
print('z^100', z**100, flush=True)
print('minpoly...', flush=True)
m = z.minpoly_over(GF(101))
print('m', m, flush=True)
