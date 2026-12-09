from sage.all import *
from sage.matrix.matrix_integer_dense import _lift_crt
print("=== _lift_crt doctest ===")
T1 = Matrix(Zmod(5), 4, 4, [1, 4, 4, 0, 2, 0, 1, 4, 2, 0, 4, 1, 1, 4, 0, 3])
T2 = Matrix(Zmod(7), 4, 4, [1, 4, 6, 0, 2, 0, 1, 2, 4, 0, 6, 6, 1, 6, 0, 5])
T3 = Matrix(Zmod(11), 4, 4, [1, 4, 10, 0, 2, 0, 1, 9, 8, 0, 10, 6, 1, 10, 0, 9])
print(_lift_crt(Matrix(ZZ, 4, 4), [T1, T2, T3]))
print("=== our residues lift ===")
K = CyclotomicField(4)
A = matrix(K, [[0,1],[-1,0]])
res = []
for p in (5, 13, 17, 29, 37):
    X = A._charpoly_mod(p)
    res.append(X)
    print("p", p, "X ring:", X.base_ring(), "type:", type(X))
M = _lift_crt(Matrix(ZZ, K.degree(), A.nrows()+1), res)
print("lift:", M)
print("=== doc example K=cyclo3 ===")
K3 = CyclotomicField(3)
z = K3.gen()
B = matrix(3, [-z, 2*z + 1, 1/2*z + 2, 1, -1/2, 2*z + 2, -2*z - 2, -2*z - 2, 2*z - 1])
print("multimodular:", B._charpoly_multimodular())
print("hessenberg:", B._charpoly_hessenberg('x'))
