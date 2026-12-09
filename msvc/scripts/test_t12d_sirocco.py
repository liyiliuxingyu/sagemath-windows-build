from sage.features.sirocco import Sirocco
print("sirocco feature:", Sirocco().is_present())
from sage.libs.sirocco import contpath_mp, contpath
from sage.rings.real_mpfr import RR
pol = list(map(RR, [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]))
res = contpath_mp(2, pol, RR(0), RR(0), 53)
print("contpath_mp:", res)
print("SIROCCO OK")
