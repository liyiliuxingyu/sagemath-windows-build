import faulthandler
faulthandler.enable()
from sage.all import *
print("start", flush=True)
p = Integer(2**127 - 1)
print("p prime?", p.is_prime(), flush=True)
F = GF(p)
print("F ok", F, type(F).__name__, flush=True)
K = GF(p**10, 't')
print("K ok", K, flush=True)
print("gen", K.gen(), flush=True)
print("DONE", flush=True)
