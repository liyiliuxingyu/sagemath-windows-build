## 95. New task board T33+ progress (goal round 1) (2026-12-06)

### T35 doctest regression: fixed several systemic Windows issues
Running the T18 core subset with **feature detection enabled** and with the
proper MSVC environment (`env_sage_dev.bat`) went from:

| file | old baseline | before fixes | after fixes |
|---|---|---|---|
| sage/misc/cachefunc.pyx | 39 | 64 | **1** |
| sage/misc/functional.py | 4 | 3 | 3 |
| sage/misc/lazy_attribute.pyx | 1 | 3 | **0** |
| rings: rational/integer_ring/rational_field | 7 | 1 | 1 |

Fixes made in this round:
1. **MSVC environment**: `sage.misc.cython` needs the MSVC/Windows-SDK
   INCLUDE/LIB, which only `D:/sn/singular-port/env_sage_dev.bat` sets (plain
   `conda activate` leaves INCLUDE empty, so cl fails with `io.h` not found).
   Doctest runs for cython-dependent tests must use env_sage_dev.bat
   (documented).
2. **cython() compiler chatter**: cl.exe/link.exe write diagnostics to stdout;
   `sage/misc/cython.py` now redirects fd 1 as well as fd 2 during the build on
   Windows and stays quiet for verbose=0, so `cython(...)` doctests no longer
   see the compiler output.
3. **CachedFunction.__doc__**: `cachefunc.pyx` used `os.linesep` (CRLF on
   Windows) in the generated 'File: ...' line; now a plain newline.
4. **FileCache paths**: `FileCache.__init__` only accepted '/' as trailing
   separator; on Windows `tmp_dir()` returns a trailing `\`, so mixed
   separators leaked into file names and doctest output.  Accept os.sep too.
5. **precompute / parallel without fork**: `sage/parallel/use_fork.py` crashed
   with `AttributeError: os.fork` on Windows; it now evaluates inputs serially
   in-process and yields the expected `((args, kwargs), value)` pairs.
   `oddprime_factors.precompute(...)` works.

### Remaining T35 failures (classified)
- `sage/misc/functional.py` (3): `sage.modular` import fails because
  `sage/matrix/matrix_cyclo_dense` init raises; consequently `ModularSymbols`
  examples fail (this is an unbuilt/broken Cython module issue, see T40/T41).
  One further failure: `multiplicative_order(mod(2,12))` exposes
  `cypari2.handle_error.PariError` instead of the upstream `ArithmeticError`
  message (PARI behaviour difference, low priority).
- `sage/interfaces/gap.py` (9 failures) is blocked on the libSingular
  multivariate factorization bug -> new task **T48**.
- `sage/misc/cachefunc.pyx` (1): disk_cached_function example needs`
  sage.modular` (same matrix_cyclo_dense blocker).

### Board state (new goal)
- T33 (PARI/GP) complete, T34 (feature enumeration) complete.
- T35 in progress (major improvement, blocked on unbuilt matrix module +
  Singular factorization).
- T36-T47 pending; T48 (libSingular factorization) added.
