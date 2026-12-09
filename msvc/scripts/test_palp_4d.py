
from sage.all import *
from sage.geometry.polyhedron.palp_database import Reflexive4dHodge
try:
    ref = Reflexive4dHodge(1, 101)
    it = iter(ref)
    first = next(it)
    print("Reflexive4dHodge(1,101) first polytope:", first)
    print("n_vertices:", first.n_vertices())
except Exception as e:
    import traceback; traceback.print_exc()
    print("Reflexive4dHodge error:", type(e).__name__, e)
print("DONE")
