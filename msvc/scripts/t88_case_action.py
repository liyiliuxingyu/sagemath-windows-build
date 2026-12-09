import faulthandler
faulthandler.enable()
from sage.all import *
print('start', flush=True)
Fq = GF(11)
A = PolynomialRing(Fq, 'T')
K = Fq.extension(2, names=('z',))
z = K.gen()
print('K ok', K, flush=True)
from sage.rings.function_field.drinfeld_modules.drinfeld_module import DrinfeldModule
phi = DrinfeldModule(A, [z, 0, 0, 1])
print('phi ok', phi, flush=True)
