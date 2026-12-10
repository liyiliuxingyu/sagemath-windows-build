p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\T18_REGRESSION_auto.md"
add = """

## Batch 2 note (src/sage/structure, 2026-12-07)

37 files run (resumed after a hung category_object run; re-run passed in 33 s).
Failures: coerce_actions (cysignals.alarm missing on Windows), dynamic_class
(sage_getfile paths), factorization (univariate ZZ unit/content normalization:
(-5)*(x-3)*(x-2) instead of (-1)*5*(x-3)*(x-2)), parent (K.list() ordering),
sage_object (NamedTemporaryFile save/load PermissionError on Windows).
All are Windows/POSIX compatibility or pre-existing normalization differences,
not new algorithm failures.  Totals across batches: 120 ok / 22 failed / 142 runs.
"""
t = open(p, encoding="utf-8").read()
if "Batch 2 note" not in t:
    open(p, "a", encoding="utf-8").write(add)
    print("report updated")
else:
    print("already")
