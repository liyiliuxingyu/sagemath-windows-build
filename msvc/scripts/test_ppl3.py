
import traceback
from sage.all import *

print("=== MILP with PPL ===")
from sage.numerical.mip import MixedIntegerLinearProgram
m = MixedIntegerLinearProgram(solver='PPL')
x = m.new_variable(integer=True, nonnegative=True)
m.set_objective(x[0] + x[1])
m.add_constraint(x[0] + 2*x[1] <= 4)
sol = m.solve()
print("solve:", m.get_values(x), "objective:", m.get_objective_value())

print("=== lattice polytope nef partitions (needs PPL) ===")
lp = lattice_polytope.cross_polytope(3)
print("dim:", lp.dim(), "nvertices:", lp.nvertices())
try:
    nps = lp.nef_partitions()
    print("nef partitions:", len(nps))
except Exception:
    traceback.print_exc()

print("=== triangulation internal ===")
pc = PointConfiguration([[0,0],[0,1],[1,0],[1,1],[-1,-1]])
print("triangulation:", pc.triangulate())

print("=== PPL H/V conversion + adjacency ===")
P = Polyhedron(vertices=[[0,0,0],[2,0,0],[0,2,0],[0,0,2],[2,2,2]], backend='ppl')
print("vertices:", sorted(tuple(v) for v in P.vertices()))
print("facets:", len(P.facets()), "edges:", len(P.edges()))
print("polar:", P.polar().dim())
print("OK")
