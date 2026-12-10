p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\matrix\matrix_cyclo_dense.pyx"
t = open(p, encoding="utf-8").read()
old = "from .misc import matrix_integer_dense_rational_reconstruction\nfrom sage.matrix.misc_flint import matrix_integer_dense_rational_reconstruction"
new = "# [local native-Windows port] do not import sage.matrix.misc here: it\n# depends on matrix_rational_sparse (linbox/givaro), which is not built on\n# Windows.  The misc_flint version imported next replaces it anyway.\nfrom sage.matrix.misc_flint import matrix_integer_dense_rational_reconstruction"
if old in t:
    t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("cyclo misc import removed")
else:
    print("pattern not found")
