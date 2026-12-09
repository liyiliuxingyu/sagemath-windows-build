import importlib
for m in ("cysignals.alarm", "cysignals", "sage.matrix.matrix_rational_sparse", "sage.matrix.matrix_modn_dense_double"):
    try:
        mod = importlib.import_module(m)
        print(m, "OK", getattr(mod, "__file__", "?"))
    except Exception as e:
        print(m, "FAIL", type(e).__name__, e)
