
from sage.all import lattice_polytope
p = lattice_polytope.cross_polytope(3)
print("dim:", p.dim(), "nv:", p.nvertices())
try:
    print("poly_x(f):", p.poly_x("f")[:120].replace("\n", " | "))
except Exception as e:
    print("poly_x failed:", type(e).__name__, str(e)[:250])
try:
    np = p.nef_partitions()
    print("nef partitions:", len(np))
except Exception as e:
    print("nef failed:", type(e).__name__, str(e)[:250])
