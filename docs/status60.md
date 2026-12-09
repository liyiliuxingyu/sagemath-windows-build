## 60. T05/T18 diagnostics: ECL limits, doctest framework fixes (2026-12-06)

### T05 maxima_lib - blocked at the ECL build API
- Maxima 5.49.0 source was downloaded from the Sage mirror
  (upstream/maxima/maxima-5.49.0.tar.gz, 46 MB) and prepared:
  autoconf-variables.lisp generated with local paths, maxima.system's
  #+msvc branch disabled, binary-ecl directory created.
- The build stops because the conda ECL 24.5.10 (package version 26.5.5) does
  not provide c:build-fasl / c:build-program / c:build-static-library (they are
  absent from the C package), so Maxima's defsystem compile path
  (maxima.system : do-compile-ecl / build-maxima-lib) cannot run.
  ECL's compile-file does work, so a workaround is possible:
  (1) patch maxima.system's do-compile-ecl to use compile-file only;
  (2) patch maxima_lib.py to load the compiled fasls through Maxima's
  defsystem ((load lisp-utils/defsystem.lisp) (mk:oos "maxima" :load))
  instead of (require 'maxima "maxima.fas");
  (3) point the autoconf variables at the local source/install tree and
  prepare the share tree.
  This is recorded as the next step for T05; ECL itself remains usable
  (ecl_eval, EclObject verified in STATUS 59).

### T18 doctest regression - first batch run, framework fixes
- A 19-file core batch was attempted.  A single passing file works
  (src/sage/misc/flatten.py: [15 tests, 1.44s wall], All tests passed), but
  the multi-file run collapses as soon as a test fails: SageSpoofInOut
  (forker.py, os.dup2-based output redirection) raises
  ValueError: I/O operation on closed file in stop_spoofing/getvalue, and the
  whole invocation is reported as "ValueError in doctesting framework".
- Two environment bugs were found and fixed on the way:
  1. sage.env.cython_aliases() crashed on Windows when pkg-config libraries
     are missing (fflas-ffpack etc.) or ECL_CONFIG is unavailable; it now
     treats missing libraries as optional on win32, skips a missing
     ECL_CONFIG, and falls back to sys.platform when os.uname is absent.
     Result: cython_aliases() returns 33 aliases instead of raising.
  2. This also removes the pkgconfig PackageNotFoundError that broke the
     cython() doctests in cachefunc.pyx.
- Next step for T18: add a Windows branch to SageSpoofInOut that captures
  output with StringIO instead of os.dup2, then rerun the core batch and
  produce the pass/fail classification file.

### T20
- T20 was paused for the doctest batch and restarted afterwards.

### Task board
- Completed: 26 of 34.  Remaining: T01/T02/T03 (GAP), T05 (in progress),
  T09, T18 (in progress), T28, T32.
