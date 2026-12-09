from sage.all import *
from sage.matrix.matrix_cyclo_dense import Matrix_cyclo_dense
print("module import OK:", Matrix_cyclo_dense)
from sage.rings.number_field.number_field import CyclotomicField
K = CyclotomicField(5)
z = K.gen()
M = MatrixSpace(K, 2, 2)
A = M([[1, z], [0, 1]])
print("type:", type(A))
print("det:", A.det())
B = A * A
print("A*A:", B)
print("trace:", A.trace())
C = matrix(K, 3, 3, [1, 2, 3, 4, 5, 6, 7, 8, 9])
print("3x3 det:", C.det())
print("ALL OK")
