import faulthandler
faulthandler.enable()
print("start", flush=True)
from sage.all import SymmetricGroup
G = SymmetricGroup(3)
print("group created", flush=True)
sgs = G.strong_generating_system(implementation="gap")
print("SGS OK:", sgs, flush=True)
print("list G:", list(G), flush=True)
print("DONE", flush=True)
