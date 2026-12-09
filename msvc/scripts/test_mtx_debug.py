
import sage.matrix.matrix_gfpn_dense as m
print("module:", m)
C = m.Matrix_gfpn_dense
print("attr:", C, "| type:", type(C), "| is type:", isinstance(C, type))
import sage.matrix.matrix_gfpn_dense as m2
print("same:", m is m2)
from sage.all import GF, MatrixSpace
F = GF(25, 'a')
MS = MatrixSpace(F, 3, 3, implementation='meataxe')
print("MS element_class:", MS.element_class, type(MS.element_class), isinstance(MS.element_class, type))
