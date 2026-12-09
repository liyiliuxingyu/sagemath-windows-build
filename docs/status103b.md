
### T51 batch-1 results (src/sage/misc, 101 files)
- **85 ok / 17 failed** (102 runs incl. smoke file), total wall time about 1.5 h
  on this 4 GB machine.
- Failure triage (first failing example / category):

| file | fails | category |
|---|---|---|
| sage_ostools.pyx | 23 | Windows: no `ls`/POSIX tools/permissions |
| sageinspect.py | 21 | `sage_getfile` path handling |
| sagedoc.py | 7 | documentation paths (`sagemath_doc_html` content) |
| temporary_file.py | 7 | POSIX permission bits (`0o077`) |
| cython.py | 3 | MSVC/editable environment expected by doctest |
| gperftools.py | 3 | optional `libprofiler` missing |
| inline_fortran.py | 3 | gfortran missing |
| package_dir.py | 3 | path doctests |
| persist.pyx | 3 | pickle cache/target paths |
| randstate.pyx | 3 | `subsage` helper |
| edit_module.py | 2 | Windows paths |
| bindable_class.py / citation.pyx / lazy_import_cache.py / misc_c.pyx | 1 each | Windows path, symbolic/FLINT feature gating, `/tmp` path, FLINT feature |
| nested_class.pyx | 1 | docstring whitespace formatting |
| latex_standalone.py | rc=64 | LaTeX conversion tool missing |
- Conclusion: no new core-algorithm failures; the failures are Windows/POSIX
  compatibility doctests, optional tools (fortran/gperftools/latex) and path
  doctests.  Detailed per-file logs are kept in `doctest_baseline_logs/`.
- Batch 2 (`src/sage/structure`) started with the same resumable driver.
