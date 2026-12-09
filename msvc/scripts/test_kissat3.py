
from sage.sat.solvers.satsolver import SAT
s = SAT('kissat')
s.add_clause((1,2)); s.add_clause((-1,)); s.add_clause((-2,))
print("kissat solve:", s())
s2 = SAT('kissat'); s2.add_clause((1,2)); s2.add_clause((-1,))
print("kissat solve2:", s2())
