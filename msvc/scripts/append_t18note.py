p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\T18_REGRESSION_auto.md"
add = """

## Batch 1 note (src/sage/misc, 2026-12-07)

85 ok / 17 failed out of 102 runs. Failures are Windows/POSIX compatibility
doctests (sage_ostools, temporary_file, sageinspect paths, sagedoc, package_dir,
edit_module, lazy_import_cache /tmp path), optional tools (gfortran, gperftools,
latex conversion) or feature-gated examples (citation symbolic, misc_c FLINT).
Per-file logs: doctest_baseline_logs/. Batch 2: src/sage/structure.
"""
t = open(p, encoding="utf-8").read()
if "Batch 1 note" not in t:
    open(p, "a", encoding="utf-8").write(add)
    print("report updated")
else:
    print("already")
