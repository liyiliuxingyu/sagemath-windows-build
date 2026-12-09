import faulthandler
faulthandler.enable()
from sage.all import *
F = GF(4); g = F.gen(); e = F(1)
m = matrix(F, [[e, g], [F(0), e]])
print("type:", type(m).__name__, flush=True)
print("rank:", m.rank(), flush=True)
print("mul:", m*m, flush=True)
print("echelon:", m.echelon_form(), flush=True)
print("OK", flush=True)
