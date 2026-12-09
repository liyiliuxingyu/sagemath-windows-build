from sage.all import *
from sage.matrix.matrix_integer_dense import _lift_crt
from sage.arith.multi_modular import MultiModularBasis
p = 3037000493
print("GF class:", type(matrix(GF(p), 1, 1, [1])))
X = matrix(GF(p), 2, 3, [1,0,1,0,0,0])
print("X list:", X.list())
mm = MultiModularBasis([p])
print("mm:", mm, "n:", len(mm), "prod:", mm.prod(), "prod/2:", mm.prod()//2)
M = Matrix(ZZ, 2, 3)
print("lift single explicit:", _lift_crt(M, [X]).list())
for q in (1073741827, 2147483629, 2147483647, 3000000019, 3037000493):
    Y = matrix(GF(q), 1, 1, [1])
    Z = _lift_crt(Matrix(ZZ,1,1), [Y])
    print("p", q, "1x1 lift:", Z[0,0], "single X 1x1:", Y[0,0])
