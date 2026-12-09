
import fpylll
print("fpylll version:", fpylll.__version__)
from fpylll import IntegerMatrix, LLL, BKZ
A = IntegerMatrix(3, 3)
for i in range(3):
    for j in range(3):
        A[i, j] = (i+1)*10 + j
LLL.reduction(A)
print("LLL ok:", [[A[i, j] for j in range(3)] for i in range(3)])
from sage.all import matrix, ZZ, QQ
M = matrix(ZZ, [[10, 11, 12], [20, 21, 22], [30, 31, 32]])
def tryit(label, fn):
    try: print(label, "->", str(fn())[:200], flush=True)
    except Exception as ex: print(label, "FAILED:", type(ex).__name__, str(ex)[:180], flush=True)
tryit("sage LLL", lambda: M.LLL())
tryit("sage LLL transfo", lambda: M.LLL(transformation=True))
tryit("sage LLL fpLLL", lambda: M.LLL(algorithm='fpLLL:proved'))
tryit("sage is_LLL_reduced", lambda: M.LLL().is_LLL_reduced())
tryit("sage BKZ", lambda: M.BKZ(block_size=2))
K = matrix(ZZ, 10, 10, [1 if i == j else 97 if i < j else 0 for i in range(10) for j in range(10)])
tryit("LLL 10x10", lambda: K.LLL().is_LLL_reduced())
print("DONE")
