
import os, tempfile
from sage.all import Polyhedron
from sage.features.threejs import Threejs
print("threejs:", Threejs().is_present())
P = Polyhedron(vertices=[[0,0],[1,0],[0,1]], backend='normaliz')
print("normaliz volume:", P.volume(), "| ehrhart:", P.ehrhart_series())
from sage.plot.plot3d.all import sphere
p = os.path.join(tempfile.gettempdir(), "p2_sphere.png")
sphere((0,0,0), 1, color='blue').save(p)
print("tachyon png:", os.path.getsize(p))
from sage.sat.solvers.satsolver import SAT
s = SAT('cryptominisat'); s.add_clause((1,2)); s.add_clause((-1,)); print("cryptominisat:", s())
print("DONE")
