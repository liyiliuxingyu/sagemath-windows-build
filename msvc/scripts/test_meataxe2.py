
from sage.all import matrix, MatrixSpace, GF
try:
    from sage.libs.meataxe import *
    print("import sage.libs.meataxe: OK")
except Exception as e:
    print("import FAILED:", type(e).__name__, str(e)[:200])
from sage.features.meataxe import Meataxe
print("feature:", Meataxe().is_present())
F = GF(25, 'a')
def tryit(label, fn):
    try: print(label, "->", str(fn())[:160], flush=True)
    except Exception as ex: print(label, "FAILED:", type(ex).__name__, str(ex)[:150], flush=True)
M = MatrixSpace(F, 3, 3, implementation='meataxe')([1,2,3, 4,5,6, 7,8,9])
print("meataxe matrix type:", type(M).__name__)
tryit("rank", lambda: M.rank())
tryit("det", lambda: M.det())
tryit("charpoly", lambda: M.charpoly())
N = MatrixSpace(F, 2, 2, implementation='meataxe')([1,2,3,5])
tryit("2x2 det", lambda: N.det())
tryit("2x2 inverse", lambda: N.inverse())
tryit("mul", lambda: (N*N).list())
tryit("rref", lambda: M.rref().list())
tryit("echelon", lambda: M.echelon_form().list())
tryit("default GF(25) type", lambda: type(matrix(F, 2, 2, [1,2,3,4])).__name__)
print("DONE")
