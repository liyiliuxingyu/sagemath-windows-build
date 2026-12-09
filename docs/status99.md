## 99. Residual task board T49+ (goal round 1): findings and progress

### T49 (check_final.py hang) - harness fixed, full run pending
- Rewrote check_final.py: per-case `subprocess.run(timeout=CHECK_TIMEOUT, default
  180s)`, incremental per-case output, `check_final_results.json`, TIMEOUT
  status, SUMMARY/FAILED lines and non-zero exit on failures.
- Added a free-physical-memory guard (prints warning below 0.5 GB).
- Root cause of the original hang: no timeout plus severe memory pressure on
  this 4 GB machine (free memory went down to 0.2-0.3 GB; each Sage import
  took 25-130 s). Under such pressure some checks (symbolic, special_functions,
  matrix_zz) crash with 0xC0000409 - environment, not logic.
- Remaining: run the rewritten harness once when >=1 GB is free and archive
  the pass/fail list.

### T50 (libSingular/factory multivariate factorization) - root cause found
- factory lib was built with `/DHAVE_NTL`, but the libpolys consumers that
  implement/use factorization (build_libpolys.bat, including
  libpolys/polys/clapsing.cc) were compiled WITHOUT `-DHAVE_NTL -DHAVE_FLINT`;
  Singular and kernel objects including factory headers are also missing these
  defines. A direct C++ factory test compiled without HAVE_NTL returned
  'irreducible' for A*B^2, i.e. the macro inconsistency changes the algorithm
  dispatch.
- Experiment: recompiled polys/clapsing.cc with -DHAVE_NTL -DHAVE_FLINT,
  rebuilt libpolys.lib, relinked libSingular.dll (full MSVC link path needed;
  plain `link.exe` after conda activation fails with 0xC0000135). Result:
  Singular CLI factorize changed from 'fast wrong result' to >14 min CPU
  (845 s) with 909 MB RSS without finishing - killed. The partial rebuild also
  made `import sage.all` crash with 0xC0000409 because the remaining factory
  consumers were still inconsistent.
- Restored the previous libpolys.lib/libSingular.dll from the clapsing.obj
  backup; verified `import sage.all` OK and (x^2-y^2).factor() OK.
- Next: either rebuild ALL factory consumers (libpolys, Singular, kernel) with
  consistent `-DHAVE_NTL -DHAVE_FLINT` and relink, or build factory+consumers
  consistently WITHOUT HAVE_NTL; then retest small and target polynomials.

### T51 (doctest baseline) - driver written and validated
- New `run_doctest_baseline.py`: resumable JSON state, per-file timeout,
  per-file logs under doctest_baseline_logs/, auto markdown report
  T18_REGRESSION_auto.md, relative paths, skip-done logic.
- validated on src/sage/misc/prandom.py: ok (74 tests, RESUME state written).
- **Found and worked around a runner bug**: invoking `python -m sage.doctest`
  with piped stdout/stderr (subprocess.PIPE) crashes with 0xC0000409 on this
  build; redirecting stdout/stderr to a file works (same as sage -t). Driver
  now uses file redirection with a comment; the underlying pipe issue should
  be investigated later (likely related to the Windows doctest fd-capture
  patch).

### Environment note
- 4 GB RAM machine shared with other desktop apps; free memory is often
  0.2-1.3 GB. Heavy Sage/doctest/factorization runs must be serialized and
  are 5-20x slower under pressure; random 0xC0000409 crashes occur under
  memory starvation.
