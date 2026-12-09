
from sage.all import *
print("sage", version())
from sage.features.graphviz import dot as dot_feature
print("dot feature:", dot_feature().is_present())
try:
    print("dot path:", dot_feature().absolute_filename())
except Exception as e:
    print("dot path error:", type(e).__name__, e)

from sage.sat.solvers.dimacs import GlucoseSyrup
s = GlucoseSyrup()
print("solver:", s)
s.add_clause((1, 2))
s.add_clause((-1, 2))
res, sol = s()
print("GlucoseSyrup SAT:", res, "solution:", sol)
s2 = GlucoseSyrup()
s2.add_clause((1,))
s2.add_clause((-1,))
res2, sol2 = s2()
print("GlucoseSyrup UNSAT:", res2, sol2)

from sage.features.databases import DatabaseReflexivePolytopes
try:
    print("polytopes_db:", bool(DatabaseReflexivePolytopes().is_present()))
    print("polytopes_db_4d:", bool(DatabaseReflexivePolytopes('polytopes_db_4d').is_present()))
except Exception as e:
    print("polytopes feature error:", type(e).__name__, e)
print("DONE")
