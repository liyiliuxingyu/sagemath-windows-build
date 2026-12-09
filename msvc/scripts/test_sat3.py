
from sage.sat.solvers.satsolver import SAT
for name in ["glucose","glucose-syrup","cryptominisat","kissat"]:
    try:
        s = SAT(name)
        s.add_clause((1,2)); s.add_clause((-1,)); s.add_clause((-2,))
        print(name, "solve:", s())
    except Exception as e:
        print(name, "FAILED:", type(e).__name__, str(e)[:120])
