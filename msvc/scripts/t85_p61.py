import faulthandler, traceback
faulthandler.enable()
from sage.all import *
p = 2**61 - 1
print("start", flush=True)
try:
    F = GF(p**2, 'I', implementation='pari_ffelt')
    print("OK", F, flush=True)
except Exception as e:
    print("EXC", type(e).__name__, e, flush=True)
    traceback.print_exc()
print("DONE", flush=True)
