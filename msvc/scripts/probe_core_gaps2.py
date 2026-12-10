
import os
from sage.all import *

def probe(label, fn):
    try:
        r = fn()
        print("OK    %-32s %r" % (label, r), flush=True)
    except Exception as e:
        print("FAIL  %-32s %s: %s" % (label, type(e).__name__, str(e)[:150]), flush=True)

x = var('x')
probe("sin(1).n()", lambda: sin(1).n())
probe("diff", lambda: diff(x^3, x))
probe("integrate", lambda: integrate(x^2, x))
probe("solve", lambda: solve(x^2 - 4, x))
probe("sum symbolic", lambda: sum(x^i, i, 0, 5))
probe("limit", lambda: limit(sin(x)/x, x, 0))
probe("factor symbolic", lambda: factor(x^2 - 1))
probe("simplify", lambda: simplify((x^2-1)/(x-1)))

def plot_probe():
    p = plot(sin(x), (x, 0, 1))
    fn = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\sym_plot_test.png'
    p.save(fn)
    return os.path.getsize(fn) > 1000
probe("plot -> png", plot_probe)

probe("PermutationGroup", lambda: PermutationGroup([[(1,2)],[(1,2,3)]]))
probe("permgroup_element import", lambda: __import__('sage.groups.perm_gps.permgroup_element'))
probe("matrix_modn_dense_double import", lambda: __import__('sage.matrix.matrix_modn_dense_double'))
probe("matrix_rational_sparse import", lambda: __import__('sage.matrix.matrix_rational_sparse'))
probe("pbori import", lambda: __import__('sage.rings.polynomial.pbori.pbori'))
probe("libs.linbox import", lambda: __import__('sage.libs.linbox'))
probe("libs.ecl import", lambda: __import__('sage.libs.ecl'))
probe("docbuild module", lambda: __import__('sage_docbuild'))
print("DONE", flush=True)
