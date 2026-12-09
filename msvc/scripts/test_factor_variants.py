from sage.all import *
R = PolynomialRing(QQ, 'x,y')
x, y = R.gens()
A = x**6 - 2*x**3*y**2 - x**2*y**3 + y**4
B = x**5 - y**2
tests = {
    "A": A,
    "B": B,
    "A*B": A*B,
    "A*B^2": A*B**2,
    "9*A*B^2": 9*A*B**2,
    "A*B^2 (no 9)": A*B**2,
    "B^2": B**2,
    "A^2": A**2,
    "(x+y)*(A*B^2)": (x+y)*A*B**2,
}
for name, g in tests.items():
    try:
        f = g.factor()
        print("%-16s deg=%2d -> %s" % (name, g.degree(), str(f)[:170]), flush=True)
    except BaseException as e:
        print(name, "ERR", type(e).__name__, str(e)[:150], flush=True)
print("--- char p ---", flush=True)
for name in ("A*B^2", "9*A*B^2"):
    g = tests[name]
    try:
        f = g.change_ring(GF(32003)).factor()
        print(name, "GF32003 ->", str(f)[:170], flush=True)
    except BaseException as e:
        print(name, "GF ERR", type(e).__name__, str(e)[:150], flush=True)
print("DONE", flush=True)
