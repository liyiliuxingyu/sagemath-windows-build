
import traceback
from sage.all import *
P = Polyhedron(vertices=[[0,0,0],[2,0,0],[0,2,0],[0,0,2],[2,2,2]], backend='ppl')
print("dim:", P.dim(), "n_vertices:", len(P.vertices()))
try:
    print("volume:", P.volume())
except Exception:
    traceback.print_exc()
print("---- integral points ----")
try:
    print(len(P.integral_points()))
except Exception:
    traceback.print_exc()
print("---- default backend ----")
Q = Polyhedron(vertices=[[0,0],[1,0],[0,1]])
print("backend:", Q.backend())
try:
    print("area:", Q.area())
except Exception:
    traceback.print_exc()
