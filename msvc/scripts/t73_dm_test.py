import faulthandler
faulthandler.enable()
from sage.all import *
print("start", flush=True)
Fq = GF(25)
print("Fq ok", flush=True)
A = PolynomialRing(Fq, 'T')
print("A ok", flush=True)
K = Fq.extension(6, names=('z12',))
print("K ok", flush=True)
z12 = K.gen()
p_root = 2*z12**11 + 2*z12**10 + z12**9 + 3*z12**8 + z12**7 + 2*z12**5 + 2*z12**4 + 3*z12**3 + z12**2 + 2*z12
print("p_root ok", flush=True)
from sage.rings.function_field.drinfeld_modules.drinfeld_module import DrinfeldModule
phi = DrinfeldModule(A, [p_root, z12**3, z12**5])
print("phi ok", phi, flush=True)
print("DONE", flush=True)
