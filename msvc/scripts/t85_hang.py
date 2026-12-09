import faulthandler, sys
faulthandler.dump_traceback_later(90, repeat=True)
from sage.all import *
p = 2**61 - 1
print("start GF(p^2)", flush=True)
F = GF(p**2, implementation='pari_ffelt')
print("OK", F, flush=True)
