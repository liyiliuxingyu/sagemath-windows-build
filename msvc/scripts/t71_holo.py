import faulthandler
faulthandler.enable()
from sage.all import *
print("start", flush=True)
K = FunctionField(GF(5), names=('x',)); K.inject_variables()
print("K", flush=True)
R = K['Y']; Y = R.gen()
L = K.extension(Y**3 - (K.gen()**3 - 1)/(K.gen()**3 - 2), names=('y',))
print("L", flush=True)
res = L.space_of_holomorphic_differentials()
print("res", res, flush=True)
print("DONE", flush=True)
