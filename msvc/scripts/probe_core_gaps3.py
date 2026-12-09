
import os
from sage.all import *

def probe(label, fn):
    try:
        r = fn()
        print("OK    %-34s %r" % (label, r), flush=True)
    except Exception as e:
        print("FAIL  %-34s %s: %s" % (label, type(e).__name__, str(e)[:160]), flush=True)

x = var('x')
probe("diff(x**3)", lambda: diff(x**3, x))
probe("integrate(x**2)", lambda: integrate(x**2, x))
probe("solve(x**2-4)", lambda: solve(x**2 - 4, x))
probe("sum(x**i)", lambda: sum(x**i, i, 0, 5))
probe("factor(x**2-1)", lambda: factor(x**2 - 1))
probe("simplify", lambda: simplify((x**2-1)/(x-1)))
probe("subs/evalf", lambda: (x**2).subs(x=2))
probe("ExpressionRing", lambda: SR(1).parent())
probe("matrix QQ dense", lambda: MatrixSpace(QQ, 2, 2)([[1,2],[3,4]]).det())
probe("matrix QQ sparse", lambda: MatrixSpace(QQ, 2, 2, sparse=True)([[1,2],[3,4]]))
probe("matrix GF(101) dense", lambda: MatrixSpace(GF(101), 2, 2)([[1,2],[3,4]]).det())
from sage.groups.perm_gps.permgroup import PermutationGroup
probe("import permgroup", lambda: PermutationGroup([[(1,2)],[(1,2,3)]]))
print("DONE", flush=True)
