import faulthandler
faulthandler.enable()
import ctypes
from sage.all import *
dll = ctypes.CDLL("m4ri-2.dll")
dll.m4ri_init()
print("m4ri_init called", flush=True)
F = GF(4)
m = matrix(F, [[F(1), F.gen()], [F(0), F(1)]])
print("type:", type(m).__name__, flush=True)
print("rank:", m.rank(), flush=True)
print("mul:", m*m, flush=True)
print("echelon:", m.echelon_form(), flush=True)
print("OK", flush=True)
