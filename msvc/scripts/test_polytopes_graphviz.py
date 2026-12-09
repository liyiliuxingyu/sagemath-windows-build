
from sage.all import *
from sage.features.databases import DatabaseReflexivePolytopes
print("polytopes_db:", bool(DatabaseReflexivePolytopes().is_present()))
try:
    print("polytopes_db_4d:", bool(DatabaseReflexivePolytopes('polytopes_db_4d').is_present()))
except Exception as e:
    print("polytopes_db_4d feature error:", type(e).__name__, e)

# graphviz rendering through Sage
try:
    G = graphs.PetersenGraph()
    p = G.plot(engine='dot')
    fn = os.path.join(os.environ.get('TEMP', 'D:\\sn\\singular-port'), 'petersen_dot.png')
    p.save(fn)
    print("graphviz plot saved:", fn, os.path.exists(fn))
except Exception as e:
    import traceback; traceback.print_exc()
    print("graphviz plot error:", type(e).__name__, e)

from sage.geometry.polyhedron.palp_database import Reflexive4dHodge
try:
    ref = Reflexive4dHodge(1, 101)
    it = iter(ref)
    first = next(it)
    print("Reflexive4dHodge(1,101) first:", first)
except Exception as e:
    import traceback; traceback.print_exc()
    print("Reflexive4dHodge error:", type(e).__name__, e)
print("DONE")
