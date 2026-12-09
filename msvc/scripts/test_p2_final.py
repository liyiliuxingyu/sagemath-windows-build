
import os, tempfile
from sage.all import Polyhedron, matrix, ZZ
from sage.features.threejs import Threejs
print("threejs:", Threejs().is_present())
print("normaliz:", Polyhedron(vertices=[[0,0],[1,0],[0,1]], backend='normaliz').volume())
from sage.plot.plot3d.all import sphere
p = os.path.join(tempfile.gettempdir(), "p2_final.png")
sphere((0,0,0), 1, color='green').save(p)
print("tachyon png bytes:", os.path.getsize(p))
from sage.sat.solvers.satsolver import SAT
for name in ["cryptominisat","glucose"]:
    s = SAT(name); s.add_clause((1,2)); s.add_clause((-1,)); s.add_clause((-2,))
    print(name, "solve:", s())
print("LLL:", matrix(ZZ,[[10,11,12],[20,21,22],[30,31,32]]).LLL().is_LLL_reduced())
print("DONE")
