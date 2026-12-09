from sage.all import *
R = PolynomialRing(QQ, 'x,y')
x, y = R.gens()
cases = [
    ("deg2", (x**2 - y**2)),
    ("deg3", (x**2-y**2)*(x+y)),
    ("deg4", (x**2-y**2)*(x**2+y**2)),
    ("deg6", (x**3-y**3)*(x**3+y**3)),
    ("deg8", (x**4-y**4)*(x**4+y**4)),
    ("deg10", (x**5-y**5)*(x**5+y**5)),
    ("target", 9*(x**6-2*x**3*y**2-x**2*y**3+y**4)*(x**5-y**2)**2),
    ("bivar2", (x**2+y**2+1)*(x+y)),
    ("y-degree", (y**2-x)*(y**3-x**2)),
]
for name, g in cases:
    f = g.factor()
    ok = len(f) > 1
    print("%-10s deg=%2d terms=%2d factors=%s" % (name, g.degree(), len(g.dict()), str(f)[:150]), flush=True)
print("DONE", flush=True)
