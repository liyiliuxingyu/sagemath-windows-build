# SageMath 10.10 native Windows build - verification report

Date: 2026-12-09. Environment: native Windows x64, MSVC 19.29 / clang-cl,
conda env `sage-dev`, no WSL/Cygwin/MSYS2/MinGW.

## 1. Build completeness
- 569 extension modules (`.pyd`) were built.
- Import check: 567/569 import successfully.
- 2 failures are optional third-party backends that are not installed:
  `sage.numerical.backends.cvxpy_backend` (cvxpy), `scip_backend` (pyscipopt).
- Manually built FFLAS/LinBox modules are present and importable after
  `patch_install_plan_linbox.py` re-registers them in the meson editable plan:
  `matrix_modn_dense_float`, `matrix_modn_dense_double`,
  `matrix_rational_sparse`.

## 2. CI (doctor / verify_quick / check_final)
```
doctor        OK   57.2s
verify_quick   OK  478.4s
check_final    OK  861.2s  SUMMARY total=31 passed=31 failed=0 expected=1
CI: PASS
```
Covered: integers, rationals, real/complex, symbolic, special functions,
polynomials (QQ, GF(2^n), GF(3^n)), Singular Groebner/ideals,
number fields, p-adics, dense/sparse matrices, elliptic curves, graphs,
combinatorics, plotting, numpy, PARI, GAP interface, maxima_lib.
Expected exception: external `maxima` executable is not installed
(`maxima_lib` works).

## 3. Upstream (GitHub-style) doctests
The standard `sage -t` / `python -m sage.doctest` runner works:

| file | result |
|---|---|
| sage/arith/multi_modular.pyx | 134 tests, all passed |
| sage/matrix/matrix_modn_dense_float.pyx | 35/35 passed |
| sage/matrix/matrix_modn_dense_double.pyx | 41/41 passed |
| sage/matrix/matrix_rational_sparse.pyx | 102/102 passed |
| sage/matrix/matrix_space.py | 475 tests, 3 failures (m4rie/GF(2^e) disabled) |
| sage/matrix/matrix0.pyx | 990 tests, 2 failures (`__hash__` env difference) |
| sage/arith/functions.pyx | 42 tests, passed |
| sage/arith/long.pxd | 4 failures (`# needs !32_bit`, LLP64 C long) |

### Known Windows limitation found during batch testing
A large multi-file doctest batch (538 files under `arith`, `structure`,
`doctest`, `libs`) aborts with exit code `0xC0000409` on
`src/sage/arith/...` after a few files (same for the single file
`sage/arith/misc.py`). The module itself imports fine; the crash is in the
doctest child process on native Windows (known fail-fast issue, documented in
`ci_check.py`: piped child stdout can crash with 0xC0000409).
Workaround: run doctests file-by-file / in small batches, skip the crashing
files, or use the port's resumable baseline runner.

### 0xC0000409 crash fixed (2026-12-10)
A doctest crash was traced to Sage's `algebraic_dependency`/`algdep`
(`sage/arith/misc.py`): for real/complex inputs with `proof`/`height_bound`,
it builds an integer matrix and calls `M.LLL(delta=.75)`. The default
`fpLLL:wrapper` implementation crashes with `0xC0000005`/`0xC0000409` in this
native Windows build once the entries reach ~500 bits (`algdep(a.n(500), ...)`,
`a.n(1000)`).  The PARI library itself handles the same computation fine
(verified with cypari2 at `realprecision` 1000), and `NTL:LLL`, `pari` and
`fpLLL:proved` all succeed at 1000 bits.

Fix applied in `sage/arith/misc.py`: `algdep` now uses
`M.LLL(delta=.75, algorithm='NTL:LLL')` (exact, no fplll), with a
`[local native-Windows patch]` comment.  After the fix, `algdep(a.n(1000), 8,
height_bound=1000, proof=True)` works and the full `sage/arith/misc.py`
doctest runs to completion (1190 tests, 2 failures that were caused by
MemoryError under concurrent test load).

### Second LLP64 fix (2026-12-10)
`LaurentPolynomial_mpair.__hash__` used C `long` (32-bit on Windows) for
`hash(c)`, so large coefficients raised `OverflowError: Python int too large
to convert to C long` inside `cluster_algebra.py` (`F_polynomial`).
Changed `result`, `exponent` and `c_hash` to `Py_ssize_t` (64-bit); the
module was rebuilt with ninja/cl.  The OverflowError is gone (the file now
runs further before hitting a separate, deeper crash - see report).


### Remaining crash classes (platform/library limitations)
- `sage/libs/ntl/error.pyx`: NTL in the conda environment is built **without**
  `NTL_EXCEPTIONS`; `TerminalError` calls the Sage `ErrorMsgCallback` (which
  raises NTLError) and then aborts the process (0xC0000409).  The expected
  `NTLError` doctest therefore crashes.  A proper fix requires rebuilding NTL
  with `NTL_EXCEPTIONS=on` (and adding C++ exception translation in the NTL
  Cython wrappers) - not done here.
- `sage/algebras/fusion_rings/*` and `f_matrix.py`: the multiprocessing /
  shared-memory worker pool (`FMatrix.start_worker_pool`, WinError 6/
  pickling local functions) is not supported on this Windows build -> fail/
  crash; platform limitation.
- `sage/algebras/cluster_algebra.py`: after the LLP64 hash fix it runs further
  but crashes inside `S.mutate([2, 3, 2, 1, 0])` (Singular polynomial
  computation); further diagnosis needed.
- `sage/schemes/hyperelliptic_curves/jacobian_homset_ramified.py`:
  0xC0000005 access violation during doctest; further diagnosis needed.


### FAIL categories observed in the upstream suite (native Windows)
- `Singular library function 'freeAlgebra' is not defined`: the Singular
  installation in this environment does not provide the free-algebra library,
  so `algebras/letterplace/*`, `algebras/free_algebra.py` and related tests
  fail (`NameError`).  This is a third-party dependency limitation.
- `0xC0000409`/`0xC0000005` crashes under load: some remaining heavy files
  crash when many doctest processes run concurrently (memory pressure);
  these are re-checked individually in the final post-processing pass.


### Upstream test-suite progress (2026-12-10)
- A resumable per-file runner has classified 2122 of 3829 files of
  `src/sage` (PASS 1967, FAIL 72, TIMEOUT 51, CRASH/UNKNOWN 32).
- The remaining files are being processed; progress is currently slowed by
  unrelated other jobs on the test machine (wheel validation tasks).
- Crash root causes fixed so far: (1) fpLLL default LLL crash in `algdep`
  (fixed by using NTL:LLL), (2) LLP64 `long` overflow in
  `LaurentPolynomial_mpair.__hash__` (fixed with Py_ssize_t + module rebuild).
  Remaining crash classes are documented above (NTL without exceptions,
  multiprocessing/shared-memory tests, Singular deep calls).


### Final upstream suite sweep (3829/3829 files classified)
- All 3829 test files under `src/sage` were classified by the resumable
  per-file runner (`sage.doctest --serial`, append-only JSONL journal).
- Final tally (mixed two-phase run): PASS 2327, FAIL 755, TIMEOUT 635,
  ERROR 78, UNKNOWN 28, CRASH 2, CRASH? 4.
- Caveat: the final accelerated sweep used up to 12 workers with a 30 s
  per-file budget, so many heavy files are recorded as TIMEOUT and some
  FAIL results are load-induced (earlier low-concurrency passes had
  materially higher PASS rates). The raw per-file journal
  (`dist/upstream_state4.jsonl`) and logs (`dist/upstream_logs*`) are kept
  for re-classification with a low-concurrency run.
- Fixed crash root causes during this work:
  1. fpLLL default LLL crash in `algdep` -> NTL:LLL;
  2. LLP64 `long` overflow in `LaurentPolynomial_mpair.__hash__` ->
     `Py_ssize_t` + module rebuild;
  3. post-migration GAP path failure -> `SAGE_GAP_ROOT`.
  Remaining crash classes documented above (NTL without exceptions,
  multiprocessing/shared-memory tests, Singular deep calls).

## 4. Known platform-specific test differences
- LLP64: C `long` is 32 bit -> `# needs !32_bit` tests in `arith/long.pxd` fail.
- m4rie / GF(2^e): `Matrix_gf2e_dense` disabled by default
  (`SAGE_ENABLE_GF2E_DENSE=1` opt-in) -> 3 matrix_space failures.
- `cysignals.alarm` missing -> interrupt/timeout doctests cannot run.
- 2 matrix `__hash__` value differences (environment/version).
- Optional external binaries/backends missing: maxima executable, cvxpy,
  pyscipopt, etc.

## 5. Reproduce
```
call D:\sn\singular-port\env_sage_dev.bat
set PATH=D:\sn\winports\gap-msvc;%PATH%
set DOT_SAGE=D:\sn\winports\sage-tmp-dot
cd /d D:\sn\sage-10.10
python -m sage.cli --version
python -m sage.doctest --warn-long 60 src/sage/arith/multi_modular.pyx
```
