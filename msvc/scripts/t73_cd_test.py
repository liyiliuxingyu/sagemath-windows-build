import faulthandler
faulthandler.enable()
from sage.all import *
print("start", flush=True)
print("gamma(-1+0i):", CDF(-1,0).gamma(), flush=True)
print("DONE", flush=True)
