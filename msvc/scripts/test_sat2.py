
import pycryptosat, pysat
print("pycryptosat:", pycryptosat.__version__ if hasattr(pycryptosat,'__version__') else "ok")
from sage.sat.solvers.satsolver import SAT
try:
    s = SAT('cryptominisat')
    print("cryptominisat instance:", type(s).__name__)
except Exception as e:
    print("cryptominisat init FAILED:", type(e).__name__, str(e)[:200])
for name in ["cryptominisat","pycosat"]:
    try:
        s = SAT(name)
        s.add_clause((1, 2)); s.add_clause((-1,)); s.add_clause((-2,))
        print(name, "solve:", s())
    except Exception as e:
        print(name, "FAILED:", type(e).__name__, str(e)[:200])
# pysat glucose/minisat
try:
    from pysat.solvers import Glucose4, Minisat22
    g = Glucose4(); g.add_clause([1,2]); g.add_clause([-1]); g.add_clause([-2])
    print("pysat glucose:", g.solve(), g.get_model())
except Exception as e:
    print("pysat FAILED:", type(e).__name__, str(e)[:200])
