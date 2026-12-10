
import traceback
from sage.all import *

print("=== symbolic feature ===", flush=True)
from sage.features.interfaces import Symbolic as SymFeature
print("feature:", SymFeature().is_present(), flush=True)

print("=== basic symbolic operations ===", flush=True)
def probe(label, fn):
    try:
        r = fn()
        print("OK    %-35s %r" % (label, r), flush=True)
    except Exception as e:
        print("FAIL  %-35s %s: %s" % (label, type(e).__name__, str(e)[:140]), flush=True)

x = var('x')
probe("var/sin", lambda: sin(1).n())
probe("differentiate", lambda: diff(x^3, x))
probe("integrate", lambda: integrate(x^2, x))
probe("solve", lambda: solve(x^2 - 4, x))
probe("sum", lambda: sum(x^i, i, 0, 5))
probe("limit", lambda: limit(sin(x)/x, x, 0))
probe("assume/floor", lambda: floor(5/2))
probe("factor symbolic", lambda: factor(x^2 - 1))

print("=== plotting ===", flush=True)
def plot_probe():
    p = plot(sin(x), (x, 0, 1))
    fn = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\sym_plot_test.png'
    p.save(fn)
    import os
    return os.path.exists(fn) and os.path.getsize(fn) > 1000
probe("plot sin -> png", plot_probe)

print("=== permutation groups ===", flush=True)
probe("PermutationGroup", lambda: PermutationGroup([[(1,2)],[(1,2,3)]]))
probe("permgroup import", lambda: __import__('sage.groups.perm_gps.permgroup_element'))

print("=== linear algebra variants ===", flush=True)
probe("matrix_modn_dense_double", lambda: __import__('sage.matrix.matrix_modn_dense_double'))
probe("matrix_rational_sparse", lambda: __import__('sage.matrix.matrix_rational_sparse'))
probe("pbori", lambda: __import__('sage.rings.polynomial.pbori.pbori'))
print("DONE", flush=True)
