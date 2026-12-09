import os, sys
env = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev"
os.add_dll_directory(os.path.join(env, "Library", "bin"))
os.add_dll_directory(os.path.join(env, "Lib", "site-packages", "cysignals"))
sys.path.insert(0, r"D:\sn\sage-10.10\src")
from sage.matrix.matrix_space import get_matrix_class
from sage.all import GF, QQ
print("GF(2^15) class:", get_matrix_class(GF(2**15), 3, 3, False, None))
print("GF(7,101):", get_matrix_class(GF(7), 101, 101, False, None))
print("GF(16007,101):", get_matrix_class(GF(16007), 101, 101, False, None))
print("GF(64):", get_matrix_class(GF(64,'z'), 2, 2, False, None))
print("GF(7,2,2):", get_matrix_class(GF(7), 2, 2, False, None))
