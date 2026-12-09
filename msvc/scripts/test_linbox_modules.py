import os, sys
env = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev"
os.add_dll_directory(os.path.join(env, "Library", "bin"))
os.add_dll_directory(os.path.join(env, "Lib", "site-packages", "cysignals"))
sys.path.insert(0, r"D:\sn\sage-10.10\src")
from sage.matrix.matrix_modn_dense_float import Matrix_modn_dense_float
from sage.matrix.matrix_modn_dense_double import Matrix_modn_dense_double
from sage.matrix.matrix_rational_sparse import Matrix_rational_sparse
print("imports OK")
from sage.all import MatrixSpace, IntegerModRing, GF, QQ
M1 = MatrixSpace(GF(7), 2, 2, implementation='linbox')([1,2,3,4])
print("linbox GF(7) type:", type(M1))
M2 = MatrixSpace(IntegerModRing(100), 2, 2, implementation='linbox')([1,2,3,4])
print("linbox Z/100 type:", type(M2))
M3 = MatrixSpace(QQ, 3, 3, sparse=True)([1,2,0, 0,3,0, 0,0,5])
print("rational sparse type:", type(M3))
print("det:", M3.det(), "rank:", M3.rank())
print("DONE")
