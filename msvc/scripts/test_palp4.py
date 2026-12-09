
from sage.features.palp import Palp
print("palp feature:", Palp().is_present())
from sage.features.lrs import Lrs
print("lrs feature:", Lrs().is_present())
from sage.geometry.lattice_polytope import LatticePolytope
from sage.all import lattice_polytope
p = lattice_polytope.cross_polytope(3)
print("polytope:", p)
try:
    print("poly_x:", p.poly_x("f")[:80])
except Exception as e:
    print("poly_x failed:", type(e).__name__, str(e)[:150])
