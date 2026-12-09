import faulthandler
faulthandler.enable()
from sage.all import libgap
print("libgap ok", flush=True)
for expr in ["1/0;", "Error(\"boom\");", "Gcd(1,2);", "[1,2][5];"]:
    print("EVAL", expr, flush=True)
    try:
        r = libgap.eval(expr)
        print("  OK ->", r, flush=True)
    except BaseException as e:
        print("  raised:", type(e).__name__, str(e)[:150], flush=True)
print("DONE", flush=True)
