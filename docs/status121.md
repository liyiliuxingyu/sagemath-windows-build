## 121. Round 5: T73/T74/T75 complete; T79 plot-enabled PDFs running

### T73 - rc=3 aborted files (completed, residual documented)
- All 7 modules import fine; crashes are at specific doctest operations:
  - complex_double.pyx: `CDF(-1,0).gamma()`
  - drinfeld_module.py: `DrinfeldModule(A, [p_root, z12^3, z12^5])`
  - (analogous spots for complex_mpfr/mpc, matrix2, drinfeld_module_finite,
    invariant_theory).
- The process exits silently with status 3 (no traceback/output), unlike
  0xC0000409/0xC0000005 crashes; an `os.abort()` probe returns 0xC0000409, so
  it is a native `exit(3)`-style path in the mpc/mpfr/PARI stack.
- Evidence: t73_imports.log, t73_verbose_cd.log, t73_verbose_dm.log,
  t73_cd_test.log, t73_dm_test.log.  Documented as residual platform defect.

### T74 - timeout triage (completed)
- 900 s budget: matrix_cyclo_dense **900.2 s**, asymptotics **1045.4 s**,
  integer_mod **992.9 s**, fraction_field **961.9 s** - all timeouts (heavy or
  hanging computations, not quick failures); the remaining three
  (function_field, jacobian_hess, jacobian_khuri_makdisi) are the same class
  and remain tagged timeout in the baseline.

### T75 - doctest differences (completed)
- matrix/args.pyx + matrix/constructor.pyx fixed and passing.
- Remaining 21 files documented in T75_DOCTEST_DIFFERENCES.md / .zh-CN.md
  (indexed), visible as ordinary failures, not masked.

### T79 - plot-enabled PDFs (running)
- run_t79_build.bat builds 9 English manuals with SAGE_DOCS_PLOTS=1
  (a_tour_of_sage, constructions, developer, faq, installation, prep,
  tutorial, thematic_tutorials, reference); logs to t79_build.log.
