
from sage.features.cddlib import CddExecutable
print("cdd feature:", CddExecutable().is_present())
from sage.all import Polyhedron, QQ
def tryit(label, fn):
    try: print(label, "->", str(fn())[:160], flush=True)
    except Exception as ex: print(label, "FAILED:", type(ex).__name__, str(ex)[:160], flush=True)
P = Polyhedron(vertices=[[0,0],[1,0],[0,1]], backend='cdd')
tryit("cdd volume", lambda: P.volume())
tryit("cdd integral points", lambda: P.integral_points())
tryit("cdd type", lambda: type(P).__name__)
tryit("default backend", lambda: Polyhedron(vertices=[[0,0],[1,0],[0,1]]).volume())
