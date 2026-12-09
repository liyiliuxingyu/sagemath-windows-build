
from sage.all import Polyhedron, QQ
def tryit(label, fn):
    try: print(label, "->", str(fn())[:170], flush=True)
    except Exception as ex: print(label, "FAILED:", type(ex).__name__, str(ex)[:170], flush=True)
tryit("default constructor", lambda: Polyhedron(vertices=[[0,0],[1,0],[0,1]]))
P = Polyhedron(vertices=[[0,0],[1,0],[0,1]])
tryit("backend name", lambda: P.backend())
tryit("volume", lambda: P.volume())
tryit("integral_points", lambda: P.integral_points())
tryit("f_vector", lambda: P.f_vector())
tryit("Vrepresentation", lambda: P.Vrepresentation())
tryit("Hrepresentation", lambda: P.Hrepresentation())
tryit("polytopes.simplex", lambda: __import__("sage.geometry.polyhedron.library", fromlist=["polytopes"]).polytopes.simplex(3).volume())
tryit("cube", lambda: Polyhedron(ieqs=[[1,1,0],[1,0,1],[1,-1,0],[1,0,-1]]).volume())
tryit("intersection", lambda: P.intersection(Polyhedron(vertices=[[0,0],[1,1]], base_ring=QQ)).vertices())
