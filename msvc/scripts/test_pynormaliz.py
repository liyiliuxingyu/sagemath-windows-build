
import PyNormaliz
print("PyNormaliz:", PyNormaliz.__version__ if hasattr(PyNormaliz,'__version__') else "ok")
from sage.all import Polyhedron, ZZ, QQ
def tryit(label, fn):
    try: print(label, "->", str(fn())[:180], flush=True)
    except Exception as ex: print(label, "FAILED:", type(ex).__name__, str(ex)[:180], flush=True)
P = Polyhedron(vertices=[[0,0],[1,0],[0,1]], backend='normaliz')
tryit("normaliz backend", lambda: P.backend())
tryit("volume", lambda: P.volume())
tryit("integral_points", lambda: P.integral_points())
C = Polyhedron(ieqs=[[0,1,0],[0,0,1],[1,-1,-1]], backend='normaliz')
tryit("hilbert_basis", lambda: C.hilbert_basis())
tryit("ehrhart_series", lambda: Polyhedron(vertices=[[0,0],[1,0],[0,1]], backend='normaliz').ehrhart_series())
tryit("h_star", lambda: Polyhedron(vertices=[[0,0],[1,0],[0,1]], backend='normaliz').h_star_polynomial())
print("DONE")
