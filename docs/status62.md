## 62. Task-board execution: T18 doctest regression batch (2026-12-06)

### Windows fixes required before doctests were usable
1. forker.py SageSpoofInOut: win32 branch with io.StringIO capture instead of
   os.dup2 (tolerant stop_spoofing/getvalue); otherwise any failing doctest
   aborted a whole file with "ValueError in doctesting framework".
2. sage_timeit.py: open('/dev/null') -> open(os.devnull); the POSIX path made
   timeit's finally close sys.stdout (which is the doctest capture on
   Windows) and killed the rest of the test.
3. sage.misc.cython() MSVC toolchain:
   - env_sage_dev.bat now sets LIB/INCLUDE to <env>\Library\{lib,include}
     (distutils' link step does not add those directories);
   - ec.lib installed in Library\lib (from the eclib port),
   - a dummy m.lib created (Sage's alias list passes -lm, MSVC has no libm),
   - TMP/TEMP shortened to D:\t to keep cython()'s nested distutils build
     paths under the Windows path limit;
   - result: cython('...') now compiles and links (CYTHON_OK).

### Regression results
- T18_REGRESSION.md contains the method, table and failure categories.
- Completed in this pass: 14 core files, 4232 tests, 64 failures.
  Highlights: flatten/misc/prandom/sage_timeit/rational_field fully pass;
  cachefunc 39, integer_mod 7, integer 6, integer_ring 5, functional 4,
  rational 2, lazy_attribute 1 failures.
- Failure categories: AttributeError 19, NameError 12, ModuleNotFoundError
  10, KeyError 7, FileNotFoundError 6, ArithmeticError 3, RuntimeError 3,
  PariError 1, ValueError 1, DeprecationWarning 1.  They are port-coverage
  failures (optional modules, maxima/GAP absence, PARI differences), not
  framework failures.
- Known limit: the multi-file batch crashes (0xC0000409) after a very large
  file (integer_mod.pyx alone took 2159 s); five remaining core files
  (integer_mod_ring, matrix_space, matrix0, element, parent) still need to be
  run individually.  Single-file runs are reliable (integer.pyx: 1203 tests,
  6 failures, 15 s).

### Task board
- Completed: 27 of 34.  Remaining: T01/T02/T03 (GAP), T05 (in progress),
  T09, T28, T32.
- T20 PDF driver restarted after the long doctest runs.

### Next
- Run the five remaining core files individually and append to
  T18_REGRESSION.md; optionally extend to additional directories.
- T05: maxima_lib bypass (compile-file + defsystem :load) or record blocked.
- T01/T02/T03: GAP feasibility conclusion; T32: capability matrix draft.
