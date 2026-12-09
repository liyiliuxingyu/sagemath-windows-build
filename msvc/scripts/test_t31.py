import os
print("POLYTOPE_DATA_DIR:", os.environ.get("POLYTOPE_DATA_DIR"))
from sage.features.databases import DatabaseReflexivePolytopes
print("polytopes_db:", bool(DatabaseReflexivePolytopes().is_present()))
print("polytopes_db_4d:", bool(DatabaseReflexivePolytopes("polytopes_db_4d").is_present()))
from sage.geometry.polyhedron.palp_database import PALPreader, Reflexive4dHodge
polys = list(PALPreader(2))
print("PALPreader(2) count:", len(polys))
first = next(iter(Reflexive4dHodge(1, 101)))
print("Reflexive4dHodge(1,101) first:", first)
print("DATA DIR CHECK OK")
