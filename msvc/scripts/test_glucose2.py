
from sage.sat.solvers.satsolver import SAT
for name in ["glucose"]:
    s = SAT(name)
    s.add_clause((1,2)); s.add_clause((-1,)); s.add_clause((-2,))
    print(name, "solve:", s())
    s2 = SAT(name)
    s2.add_clause((1,2)); s2.add_clause((-1,))
    print(name, "solve2:", s2())
