
from sage.all import *
ok = []
def tryit(label, fn, expect=None):
    try:
        r = fn()
        ok.append(label)
        print("OK  ", label, "->", str(r)[:120])
    except Exception as ex:
        print("FAIL", label, ":", type(ex).__name__, str(ex)[:150])
# P1: cdd
tryit("cdd polyhedron", lambda: Polyhedron(vertices=[[0,0],[1,0],[0,1]]).volume())
tryit("cdd backend", lambda: Polyhedron(vertices=[[0,0],[1,0],[0,1]]).backend())
# P1: meataxe
F = GF(25, 'a')
tryit("meataxe matrix", lambda: type(matrix(F,2,2,[1,2,3,4])).__name__)
tryit("meataxe det", lambda: matrix(F,2,2,[1,2,3,5]).det())
# P1: eclib
E = EllipticCurve('37a1')
tryit("eclib rank", lambda: E.rank())
tryit("eclib regulator", lambda: E.regulator())
tryit("eclib saturation", lambda: E.saturation(E.gens()))
tryit("eclib gens", lambda: E.gens())
# P1: fplll/fpylll
M = matrix(ZZ, [[10,11,12],[20,21,22],[30,31,32]])
tryit("fpylll LLL", lambda: M.LLL().is_LLL_reduced())
tryit("fpylll BKZ", lambda: M.BKZ(block_size=2).is_LLL_reduced())
import fpylll; print("fpylll:", fpylll.__version__)
print("DONE,", len(ok), "checks")
