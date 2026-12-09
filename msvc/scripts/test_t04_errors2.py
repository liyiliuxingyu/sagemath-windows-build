from sage.all import *
for f, name in [
    (lambda: solve(x**2 - 1 == 0, x), "solve"),
    (lambda: simplify((x**2 - 1)/(x - 1)), "simplify"),
    (lambda: limit(sin(x)/x, x, 0), "limit"),
    (lambda: factor(x**2 - 1), "factor (no maxima)"),
    (lambda: expand((x+1)**2), "expand (no maxima)"),
]:
    try:
        print(name, "->", f())
    except Exception as e:
        print(name, "RAISED", type(e).__name__, ":", str(e)[:150])
print("DONE")
