import faulthandler
faulthandler.enable()
from sage.all import *
print("import sage.all ok", flush=True)
from sage.rings.finite_rings.finite_field_givaro import FiniteField_givaro
K = GF(9, 'a', implementation='givaro')
print("GF(9 givaro):", type(K).__name__, K.gen(), "| mod:", K.modulus(), flush=True)
print("2^5:", K(2)^5, flush=True)
L = GF(16, 'b', implementation='givaro')
print("GF(16 givaro):", type(L).__name__, L.gen(), flush=True)
print("default GF(4):", type(GF(4)).__name__, flush=True)
print("DONE", flush=True)
