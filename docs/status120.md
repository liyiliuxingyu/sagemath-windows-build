## 120. Round 4: T74 timeout triage (partial data), T75 report, T79 prepared

### T74 - timeout triage in progress (900 s budget)
- matrix_cyclo_dense.pyx: **timeout 900.2 s** (real hang / very slow)
- asymptotics_multivariate_generating_functions.py: **timeout 1045.4 s**
- integer_mod.pyx, fraction_field.py, function_field.py, jacobian_hess.py,
  jacobian_khuri_makdisi.py still running (same 900 s budget).
- Interpretation so far: these are machine-time-heavy or genuinely hanging
  computations, not quick crashes; the triage log tags them as 'timeout'.

### T75 - doctest difference triage (report complete)
- Fixed 2 files with port-local doctest updates:
  matrix/args.pyx (numpy 2.x array repr/line wrapping -> ellipsis pattern),
  matrix/constructor.pyx (LLP64 C long overflow -> OverflowError expected).
- Remaining 21 files have concrete causes recorded in
  `T75_DOCTEST_DIFFERENCES.md` / `.zh-CN.md` (indexed): givaro-dependent
  files (5), maxima/cysignals environment (3), matrix implementation
  selection + hash (2), function-field/Singular differences (6),
  algebraic-closure hash, complex_arb root isolation, NTL modulus, homset
  ordering, residue field, integer (1 each).  They remain visible as ordinary
  failures in T59_DOCTEST_CLASSIFICATION.md (not masked as expected).

### T79 - plot-enabled PDFs prepared
- `run_t79_build.bat` builds all 9 buildable English manuals with
  `SAGE_DOCS_PLOTS=1` and `SAGE_DOCBUILD_SKIP_SOURCES=1` (a_tour_of_sage,
  constructions, developer, faq, installation, prep, tutorial,
  thematic_tutorials, reference), logging to t79_build.log; to be started
  after the T74 doctest run finishes (Sage must not run concurrently).

### T73 - aborted files
- Fresh logs for the 7 rc=3 files show no doctest failures and no summary -
  the child process dies before producing output (abort during module
  import/initialisation), consistent with the earlier access-violation
  class; standalone serial runs are needed to capture a traceback once the
  T74 run is finished.
