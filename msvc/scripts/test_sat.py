
import pycryptosat, pysat
print("pycryptosat:", pycryptosat.__version__ if hasattr(pycryptosat,'__version__') else "ok", "| pysat:", pysat.__version__)
import sage.sat.solvers as S
print("sage.sat.solvers attrs:", [x for x in dir(S) if not x.startswith('_')][:25])
from sage.sat.solvers.satsolver import SAT
print("SAT solvers:", SAT().available_solvers() if hasattr(SAT(),'available_solvers') else "n/a")
for name in ["cryptosat","pycosat"]:
    try:
        s = SAT(name)
        s.add_clause((1, 2))
        s.add_clause((-1,))
        s.add_clause((-2,))
        print(name, "solve:", s())
    except Exception as e:
        print(name, "FAILED:", type(e).__name__, str(e)[:150])
