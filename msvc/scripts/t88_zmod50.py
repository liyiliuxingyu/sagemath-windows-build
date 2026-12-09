import faulthandler
faulthandler.enable()
from sage.all import *
print("start", flush=True)
R = PolynomialRing(Zmod(2**50), 'x')
print("R", R, flush=True)
print("gen", R.gen(), flush=True)
print("roots", (R.gen() + 1).roots(multiplicities=False), flush=True)
print("DONE", flush=True)
