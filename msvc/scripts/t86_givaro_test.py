import faulthandler
faulthandler.enable()
from sage.all import *
print("import sage.all ok", flush=True)
from sage.rings.finite_rings.element_givaro import FiniteField_givaro
print("element_givaro import ok", flush=True)
K = GF(9, implementation='givaro')
print("GF(9 givaro):", type(K).__name__, flush=True)
print("gen:", K.gen(), flush=True)
print("2^5 mod 9:", K(2)^5, flush=True)
L = GF(16, implementation='givaro')
print("GF(16 givaro):", type(L).__name__, L.gen(), flush=True)
print("DONE", flush=True)
