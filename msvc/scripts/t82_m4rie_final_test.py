import faulthandler
faulthandler.enable()
from sage.all import *
F = GF(4)
m = matrix(F, [[F(1), F.gen()], [F(0), F(1)]])
print("type:", type(m).__name__, flush=True)
print("rank:", m.rank(), flush=True)
print("mul:", m*m, flush=True)
print("echelon:", m.echelon_form(), flush=True)
F8 = GF(8)
n = matrix(F8, [[F8.gen(), F8(1)], [F8(0), F8.gen()]])
print("rank8:", n.rank(), flush=True)
print("OK", flush=True)
