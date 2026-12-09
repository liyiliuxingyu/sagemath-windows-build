
from sage.all import GF, MatrixSpace, vector
F = GF(2**8, 'a'); M = MatrixSpace(F, 3, 3)
I = M.one()
print("det I:", I.det())
print("inverse I:", I.inverse()[0,0])
A = M([2,3,1, 1,2,5, 4,1,7])
print("det A:", A.det())
if A.det():
    print("inverse ok:", (A*A.inverse()) == I)
    print("solve ok:", A*A.solve_right(vector(F,[1,2,3])) == vector(F,[1,2,3]))
print("OK")
