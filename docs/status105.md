## 105. Round 4: T51 complete - residual task board 59/59 done

### T51 doctest baseline (complete)
- `run_doctest_baseline.py` hardened: `Popen` + `taskkill /F /T` per-file
  timeout (subprocess.run timeout did not kill the doctest process tree),
  file redirection (never PIPE), resumable JSON state, per-file logs,
  automatic `T18_REGRESSION_auto.md` report.
- Batch 1 `src/sage/misc` (101 files): 85 ok / 17 failed.
- Batch 2 `src/sage/structure` (37 files): completed; failures classified
  below.
- Cumulative: **142 runs, 120 ok, 22 failed**; every failure is Windows/POSIX
  compatibility, an optional external tool/feature, or a pre-existing
  normalization difference:
  - Windows: no `ls`/POSIX tools (sage_ostools, temporary_file,
    lazy_import_cache `/tmp`), file locking (NamedTemporaryFile save,
    sage_object), missing `cysignals.alarm` (coerce_actions), path-based
    doctests (sage_getfile / package_dir / edit_module / dynamic_class),
  - missing optional tools: gfortran, gperftools/libprofiler, latex
    conversion, doc HTML content (sagedoc),
  - pre-existing port differences: univariate ZZ factorization content
    normalization `(-5)` vs `(-1)*5` (factorization.py), number-field
    `K.list()` ordering, docstring whitespace (nested_class).
- Remaining directories can be resumed at any time with the same driver.

### Capability matrix (clean run)
- Fixes: `sage/features/gap.py` now catches `GAPError` from `LoadPackage`
  (dynamic-module packages) and reports them absent; `build_capability.py`
  imports `sage.all` so lazy attributes exist for JoinFeature probes.
- Result: **139 features, present 105, absent 34, errors 0**;
  `CAPABILITY_MATRIX.md` regenerated.  `gap_package_design` /
  `gap_package_polenta` now present (pure GAP packages); atlasrep/hap absent
  (need dynamic modules); lrslib present; linbox/givaro/fflas absent.

### Residual board T49-T57: all complete
| task | outcome |
|---|---|
| T49 | check_final rewritten, 30/31 pass in ~119 s (only external maxima binary missing) |
| T50 | factorization retries in Sage + Singular interface; gap.py doctest all pass |
| T51 | resumable doctest baseline, 2 batches / 142 runs, failure triage |
| T52 | hyph-utf8 + french.ldf fallback; French PDFs built; plot PDF verified; ja/zh blocked (no pLaTeX/CJK engine) |
| T53 | GAP dynamic modules unsupported; pure GAP packages verified |
| T54 | linbox/givaro/fflas: no win-64 builds/sources -> native port out of scope |
| T55 | lrslib ported (conda-forge win-64) -> feature True; others unavailable |
| T56 | no reproducible ECL abort; external maxima binary missing; stress stable |
| T57 | ENVIRONMENT.md + run_verify.bat + patch inventory |

### Critical performance finding (already in STATUS 101)
- The editable-loader install plan is now parsed only once; `import sage.all`
  ~250 s -> ~7 s.  Keep `patch_editable_loader.py` applied after any
  editable-hook reinstall.
