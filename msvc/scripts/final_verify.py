import sys, time, traceback
t0 = time.time()
from sage.all import *
res = {}
res["sage_all_import"] = round(time.time() - t0, 1)
for name, expr in [
    ("var", "var('x')"),
    ("expand", "expand((x + 1) * (x - 1))"),
    ("factor_int", "factor(360)"),
    ("integral", "integral(x * x, x)"),
    ("diff", "diff(x^3, x)"),
    ("matrix_det", "matrix([[1, 2], [3, 4]]).det()"),
    ("finite_field", "GF(2**8).order()"),
    ("graph", "Graph([(1, 2)]).num_edges()"),
]:
    try:
        res[name] = str(eval(expr))
    except Exception as exc:
        res[name] = "ERROR: " + type(exc).__name__ + ": " + str(exc)[:120]
for k, v in res.items():
    print(k, "=", v)
print("TOTAL_SECONDS", round(time.time() - t0, 1))
print("FINAL_VERIFY_DONE")
