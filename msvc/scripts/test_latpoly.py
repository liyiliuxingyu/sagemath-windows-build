
from sage.all import lattice_polytope
p = lattice_polytope.cross_polytope(3)
print("polytope:", p.dim(), "lattice dim:", p.lattice_dim())
print("vertices:", p.nvertices())
try:
    print("poly_x(f):", p.poly_x("f")[:120].replace("\n", " | "))
except Exception as e:
    print("poly_x failed:", type(e).__name__, str(e)[:200])
try:
    np = p.nef_partitions(compute_hodge_numbers=False)
    print("nef partitions:", len(np))
except Exception as e:
    print("nef failed:", type(e).__name__, str(e)[:200])
