
from sage.all import GF, MatrixSpace
import sage.matrix.matrix_gfpn_dense as m
F = GF(25, 'a')
MS = MatrixSpace(F, 3, 3, implementation='meataxe')
E = MS.Element
print("Element:", E)
print("is same:", E is m.Matrix_gfpn_dense)
print("type(E):", type(E))
print("isinstance(E,type):", isinstance(E, type))
print("mro:", getattr(E, "__mro__", None))
print("dictoffset:", getattr(E, "__dictoffset__", None))
print("module:", getattr(E, "__module__", None))
