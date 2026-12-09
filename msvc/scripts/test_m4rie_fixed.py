
from sage.all import GF, MatrixSpace
F = GF(2**8, 'a'); M = MatrixSpace(F, 3, 3)
A = M([1,2,3,4,5,6,7,8,9]); B = M([2,1,0,0,1,2,3,0,1])
print("type:", type(A).__name__)
print("det A:", A.det(), "det B:", B.det(), "det I:", M.one().det())
print("rank:", A.rank(), "charpoly:", A.charpoly(), "minpoly:", A.minpoly())
print("mul:", (A*B)[0,0], "solve:", A.solve_right(__import__('sage.all',fromlist=['vector']).vector(F,[1,2,3])))
print("inverse B:", B.inverse()[0,0])
print("OK")
