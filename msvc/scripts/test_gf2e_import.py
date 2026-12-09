import os, sys
env = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev"
os.add_dll_directory(os.path.join(env, "Library", "bin"))
os.add_dll_directory(os.path.join(env, "Lib", "site-packages", "cysignals"))
sys.path.insert(0, r"D:\sn\sage-10.10\src")
try:
    from sage.matrix import matrix_gf2e_dense
    print("gf2e import OK:", matrix_gf2e_dense.Matrix_gf2e_dense)
except Exception as e:
    import traceback; traceback.print_exc()
