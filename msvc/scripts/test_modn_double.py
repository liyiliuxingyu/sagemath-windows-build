import os, sys, importlib.util
env = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev"
os.add_dll_directory(os.path.join(env, "Library", "bin"))
os.add_dll_directory(os.path.join(env, "Lib", "site-packages", "cysignals"))
sys.path.insert(0, r"D:\sn\sage-10.10\src")
import sage.matrix.matrix_space  # minimal imports
from sage.rings.finite_rings.integer_mod_ring import IntegerModRing
from sage.rings.finite_rings.integer_mod import IntegerMod_int64
pyd = r"D:\sn\sage-10.10\build\cp312\src\sage\matrix\matrix_modn_dense_double.cp312-win_amd64.pyd"
spec = importlib.util.spec_from_file_location("matrix_modn_dense_double", pyd)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
print("module loaded:", mod)
R = IntegerModRing(100)
M = mod.Matrix_modn_dense_double(R, 2, 2, [1,2,3,4])
print("M:", M)
print("det:", M.det())
print("DONE")
