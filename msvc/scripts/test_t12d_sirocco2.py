from sage.features.sirocco import Sirocco
print("sirocco feature:", Sirocco().is_present())
from sage.libs.sirocco import contpath
from sage.rings.real_mpfr import RR
pol = list(map(RR, [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]))
print("calling contpath (double path)...", flush=True)
res = contpath(2, pol, RR(0), RR(0))
print("contpath:", res, flush=True)
print("SIROCCO DOUBLE OK")
