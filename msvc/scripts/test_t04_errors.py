from sage.all import *
import traceback
for f, name in [
    (lambda: solve(x^2 - 1 == 0, x), "solve"),
    (lambda: simplify((x^2 - 1)/(x - 1)), "simplify"),
    (lambda: limit(sin(x)/x, x, 0), "limit"),
]:
    try:
        print(name, "->", f())
    except Exception as e:
        print(name, "RAISED", type(e).__name__, ":", str(e)[:200])
print("DONE")
