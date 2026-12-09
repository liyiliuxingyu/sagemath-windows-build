import faulthandler
faulthandler.enable()
from sage.all import *
Fq = GF(11)
K = Fq.extension(2, names=('z',))
z = K.gen()
print('K', K, 'z', z, flush=True)
print('minpoly over Fq...', flush=True)
m = z.minpoly_over(Fq)
print('m', m, flush=True)
