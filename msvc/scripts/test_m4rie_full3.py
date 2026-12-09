
from sage.all import GF, MatrixSpace, vector
F = GF(2**8, 'a'); M = MatrixSpace(F, 3, 3)
I = M.one()
A = M([1,2,0, 0,1,0, 0,0,1])
print("det:", A.det())
print("inv ok:", (A * A.inverse()) == I)
print("solve ok:", A * A.solve_right(vector(F,[1,2,3])) == vector(F,[1,2,3]))
print("charpoly:", A.charpoly(), "minpoly:", A.minpoly())
print("OK")
