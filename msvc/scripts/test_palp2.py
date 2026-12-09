import time
import sys
from sage.geometry.polyhedron.palp_database import PALPreader, Reflexive4dHodge

polys = list(PALPreader(2))
print("PALPreader(2) count:", len(polys), "first:", polys[0])

ref = Reflexive4dHodge(1, 101)
first = next(iter(ref))
print("Reflexive4dHodge(1,101) first:", first)
print("ALL OK")
