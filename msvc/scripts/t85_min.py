import sys, faulthandler
faulthandler.enable()
print("A: importing sage.all", flush=True)
from sage.all import *
print("B: imported", flush=True)
F = GF(65537)
print("C: GF(65537) ok", flush=True)
R = PolynomialRing(F, 'x')
print("D: polynomial ring ok", R, flush=True)
x = R.gen()
print("E: gen ok", x, flush=True)
print("F: factor", (x**2 + 1).factor(), flush=True)
print("DONE", flush=True)
