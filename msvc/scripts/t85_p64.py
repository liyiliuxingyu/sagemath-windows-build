import faulthandler
faulthandler.enable()
from sage.all import *
p = 2**64 + 13
print("start", flush=True)
F = GF(p**2, 'I', implementation='pari_ffelt')
print("OK", F, flush=True)
