
from sage.all import *
print("sage version:", version())
import ppl
print("ppl module:", ppl.__file__)
print("ppl version:", getattr(ppl, "__version__", "?"))

# Polyhedron backend
P = Polyhedron(vertices=[[0,0,0],[2,0,0],[0,2,0],[0,0,2],[2,2,2]], backend='ppl')
print("backend PPL: dim", P.dim(), "volume", P.volume(), "n_vertices", len(P.vertices()))
print("H-rep lines:", len(P.Hrepresentation()), "V-rep:", len(P.Vrepresentation()))
print("integral points:", len(P.integral_points()))

# default backend
Q = Polyhedron(vertices=[[0,0],[1,0],[0,1]])
print("default backend:", Q.backend(), "area:", Q.area())

# mixed integer linear programming with PPL
from sage.numerical.mip import MixedIntegerLinearProgramming
p = MixedIntegerLinearProgramming(solver='PPL')
p.add_variable('x', 2)
p.set_objective(p[0] + p[1])
p.add_constraint(p[0] + 2*p[1] <= 4)
print("MIP PPL solve:", p.solve(), "objective:", p.get_objective_value())

# ppl_features
from sage.features import PythonModule
print("ppl feature:", PythonModule("ppl", spkg='pplpy', type='standard').is_present())

# lattice polytope (nef partitions used PPL)
lp = lattice_polytope.cross_polytope(3)
print("lattice polytope dim:", lp.dim())
try:
    nps = lp.nef_partitions()
    print("nef partitions count:", len(nps))
except Exception as e:
    print("nef partitions failed:", type(e).__name__, str(e)[:200])
print("OK")
