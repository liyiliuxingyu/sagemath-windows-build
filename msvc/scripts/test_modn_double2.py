import os, sys
env = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev"
os.add_dll_directory(os.path.join(env, "Library", "bin"))
os.add_dll_directory(os.path.join(env, "Lib", "site-packages", "cysignals"))
sys.path.insert(0, r"D:\sn\sage-10.10\src")
print("--- normal import attempt ---")
try:
    from sage.matrix.matrix_modn_dense_double import Matrix_modn_dense_double
    print("normal import OK:", Matrix_modn_dense_double)
except Exception as e:
    print("normal import FAIL:", type(e).__name__, e)
print("--- MatrixSpace implementation=linbox ---")
try:
    from sage.all import MatrixSpace, IntegerModRing
    R = IntegerModRing(100)
    MS = MatrixSpace(R, 2, 2, implementation='linbox')
    M = MS([1,2,3,4])
    print("M:", M, "hash/type:", type(M))
    print("det:", M.det())
    print("rank:", M.rank())
    print("charpoly:", M.charpoly())
except Exception as e:
    import traceback; traceback.print_exc()
