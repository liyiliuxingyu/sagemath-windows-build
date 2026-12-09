
import PyNormaliz
print("PyNormaliz ok")
from sage.all import Polyhedron, ZZ
def tryit(label, fn):
    try: print(label, "->", str(fn())[:200], flush=True)
    except Exception as ex: print(label, "FAILED:", type(ex).__name__, str(ex)[:200], flush=True)
P = Polyhedron(vertices=[[0,0],[1,0],[0,1]], backend='normaliz')
tryit("backend", lambda: P.backend())
tryit("volume", lambda: P.volume())
tryit("integral_points", lambda: P.integral_points())
tryit("ehrhart_series", lambda: P.ehrhart_series())
tryit("h_star", lambda: P.h_star_polynomial())
C = Polyhedron(ieqs=[[0,1,0],[0,0,1],[1,-1,-1]], backend='normaliz')
tryit("hilbert_basis", lambda: C.hilbert_basis())
print("DONE")
