import os, sys
env = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev"
os.add_dll_directory(os.path.join(env, "Library", "bin"))
os.add_dll_directory(os.path.join(env, "Lib", "site-packages", "cysignals"))
sys.path.insert(0, r"D:\sn\sage-10.10\src")
from sage.matrix.matrix_modn_dense_double import Matrix_modn_dense_double
print("normal import OK:", Matrix_modn_dense_double)
from sage.all import MatrixSpace, IntegerModRing
R = IntegerModRing(100)
MS = MatrixSpace(R, 2, 2, implementation='linbox')
M = MS([1,2,3,4])
print("type:", type(M))
print("M:", M)
print("det:", M.det(), "rank:", M.rank(), "charpoly:", M.charpoly())
