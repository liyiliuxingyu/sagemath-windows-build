
from sage.all import matrix, GF
try:
    from sage.matrix.matrix_gfpn_dense import Matrix_gfpn_dense
    print("import Matrix_gfpn_dense: OK")
except Exception as e:
    print("import FAILED:", type(e).__name__, str(e)[:200])
F = GF(25, 'a')
M = matrix(F, 3, 3, [1,2,3, 4,5,6, 7,8,9])
print("matrix type:", type(M).__name__)
def tryit(label, fn):
    try: print(label, "->", str(fn())[:160], flush=True)
    except Exception as ex: print(label, "FAILED:", type(ex).__name__, str(ex)[:160], flush=True)
tryit("rank", lambda: M.rank())
tryit("det", lambda: M.det())
tryit("charpoly", lambda: M.charpoly())
N = matrix(F, 2, 2, [1,2,3,5])
tryit("2x2 det", lambda: N.det())
tryit("2x2 inverse", lambda: N.inverse())
tryit("mul", lambda: (N*N).list())
tryit("rref", lambda: M.rref().list())
tryit("transpose", lambda: M.transpose().list())
tryit("GF(16)", lambda: type(matrix(GF(16,'b'), 2, 2, [1,2,3,4])).__name__)
tryit("GF(256)", lambda: type(matrix(GF(256,'c'), 2, 2, [1,2,3,4])).__name__)
print("DONE")
