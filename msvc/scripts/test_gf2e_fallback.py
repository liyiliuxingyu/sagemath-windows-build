
from sage.all import GF, MatrixSpace, matrix
F = GF(2**8, 'a')
A = MatrixSpace(F, 3, 3)([1,2,3,4,5,6,7,8,9])
print("type:", type(A).__name__)
print("det:", A.det())
print("rank:", A.rank())
B = MatrixSpace(F, 3, 3)([2,1,0,0,1,2,3,0,1])
print("mul:", (A*B)[0,0])
print("OK")
