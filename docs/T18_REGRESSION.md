# T18 doctest regression - first core batch (native Windows port)

Date: 2026-12-06
Method: `sage -t --serial` on a curated core set (Windows in-process serial
dispatcher), after the Windows fixes below.  Logs:
t18_batch1.log (9 files), t18_batch2.log (4 files), t18_integer.log.

## Windows fixes applied before this run
1. forker.py SageSpoofInOut got a win32 branch (io.StringIO capture instead of
   os.dup2; tolerant stop_spoofing/getvalue) - otherwise any failing doctest
   aborted the whole file as "ValueError in doctesting framework".
2. sage_timeit.py used open('/dev/null') -> open(os.devnull).
3. sage.env.cython_aliases(): missing pkg-config libraries / ECL_CONFIG /
   os.uname are tolerated on win32.
4. sage.misc.cython(): MSVC link needs the conda Library\lib on LIB; env
   sage-dev now sets LIB/INCLUDE, ec.lib was installed (from the eclib port)
   and a dummy m.lib was created (Sage's alias list contains -lm).

## Results (files completed)

| file | tests | failures | wall |
|---|---|---|---|
| sage/misc/cachefunc.pyx | 856 | 39 | 42 s |
| sage/misc/functional.py | 241 | 4 | 9 s |
| sage/misc/prandom.py | 72 | 0 | 1 s |
| sage/misc/randstate.pyx | 0 | 0 | <1 s |
| sage/misc/flatten.py | 15 | 0 | <1 s |
| sage/misc/misc.py | 142 | 0 | <1 s |
| sage/misc/sage_timeit.py | 35 | 0 | 3 s |
| sage/misc/lazy_attribute.pyx | 100 | 1 | 4 s |
| sage/misc/sage_ostools.py | 0 | 0 | <1 s |
| sage/rings/integer.pyx (single run) | 1203 | 6 | 15 s |
| sage/rings/rational.pyx | 553 | 2 | 18 s |
| sage/rings/integer_ring.pyx | 226 | 5 | 5 s |
| sage/rings/rational_field.py | 202 | 0 | 4 s |
| sage/rings/finite_rings/integer_mod.pyx | 587 | 7 | 2159 s |

Totals for the completed files: 4232 tests, 64 failures.

## Failure classification (from the logs)

| category | count | typical cause |
|---|---|---|
| AttributeError | 19 | cascading after a skipped/failed cython example |
| NameError | 12 | cascading after failed definition |
| ModuleNotFoundError | 10 | optional modules not ported (GAP-dependent / linbox / etc.) |
| KeyError | 7 | category/registry lookups that expect GAP or database data |
| FileNotFoundError | 6 | missing optional data files / executables |
| ArithmeticError | 3 | doctest examples relying on maxima/ECL simplification |
| RuntimeError | 3 | cython()/pari environment differences |
| PariError | 1 | PARI behaviour differences on Windows |
| ValueError | 1 | input validation difference |
| DeprecationWarning | 1 | warning marker mismatch |

None of the failures are caused by the doctest framework itself after the
fixes above; they are port-coverage failures.

## Known limitation of the batch runner
- The multi-file batch crashes (0xC0000409 stack buffer overrun) after a very
  large/slow file; integer_mod.pyx alone took 2159 s and then the process died
  before the remaining files could run.  Per-file runs are fine
  (integer.pyx: 1203 tests/6 failures, 15 s).
- Files not yet covered in this batch:
  rings/finite_rings/integer_mod_ring.py, matrix/matrix_space.py,
  matrix/matrix0.pyx, structure/element.pyx, structure/parent.pyx.
  Run them individually (or in small groups) with:
      sage -t --serial <files...>

## How to reproduce one file
    call D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat
    cd D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
    sage -t --serial src/sage/misc/flatten.py

## Next actions for a full regression
- run the five remaining core files individually and append their results;
- extend the list to rings/, matrix/, structure/, graphs/ directories in small
  batches (2-5 files), always checking that a single large file is run alone;
- keep the per-file timeout in mind (integer_mod.pyx needed 36 min).

## Batch 3 - the remaining five core files (2026-12-06)

Run individually with `sage -t --serial` (logs t18_src_*.log):

| file | tests | failures | status |
|---|---|---|---|
| sage/matrix/matrix0.pyx | 944 | 30 | failures |
| sage/matrix/matrix_space.py | 394 | 32 | failures |
| sage/rings/finite_rings/integer_mod_ring.py | - | - | CRASH (0xC0000005) |
| sage/structure/element.pyx | 402 | 14 | failures |
| sage/structure/parent.pyx | 257 | 4 | failures |

Batch 3 totals: 1997 tests, 80 failures; integer_mod_ring.py crashes the
doctest process (0xC0000005) even when run alone, matching the earlier batch
crash pattern for large files - it needs to be investigated separately (the
known failing/known-crashing list is documented here so the parent task can be
reopened if a fix is found).

Cumulative for the T18 regression (batches 1-3): 6229 tests, 144 failures.
