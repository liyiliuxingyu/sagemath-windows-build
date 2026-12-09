# T94 - Multi-ABI wheels (CPython 3.12 / 3.13 / 3.14) - work in progress

Date: 2026-12-10.

## Goal
Native Windows wheels of SageMath 10.10 for CPython 3.12, 3.13 and 3.14,
each built with its own Python toolchain and Python-extension dependencies.

## Progress
### T100 - Python toolchains (done)
- CPython **3.13.17** installed at `D:\sn\py313`
  (`python313.lib`, CPython headers); pip 26.2.2.
- CPython **3.14.11** installed at `D:\sn\py314`
  (`python314.lib`, CPython headers); pip 26.3.
- MSVC 19.29 / clang-cl toolchain shared with the existing port.

### T101 - Python-side dependencies (done for 3.13/3.14)
Installed in `D:\sn\venv313` / `D:\sn\venv314`:
- numpy 2.5.5, scipy 1.18.1, gmpy2 2.3.2 (Windows wheels),
- cysignals 1.13.1, memory_allocator 0.2.1 (Windows wheels),
- conway-polynomials 0.10, primecountpy 0.2.1 (Windows wheels),
- sympy, mpmath, networkx, six, jinja2, cython 3.3.2, meson 1.12.1,
  meson-python 0.22.1, pkgconfig 1.6.0, setuptools, wheel, ipython, ...
- **cypari2 2.2.9** built from sdist for cp313 and cp314 against the
  existing conda PARI 2.17.3 (headers in `.../Library/include/pari`,
  `pari.lib`); patches needed for MSVC:
  - `run_command(cc, '-v')` and `args: ['-v']` removed (cl rejects `-v`),
  - `pari_datadir` uses a combined dir `D:\sn\pari-share` with
    `pari.desc` + elldata/galdata/seadata,
  - build against `-Dpari_prefix=.../Library`.
- `fpylll` / `pplpy` are not available as Windows wheels for 3.13/3.14;
  verified that `from sage.all import *` works **without** them
  (cp312 test), so they are optional for the core wheel.

### T102 - Sage extension modules (in progress)
- `meson setup build/cp313` and `build/cp314` succeeded (516 targets,
  C libs reused from the conda env: gmp/mpfr/flint/m4ri/gsl/gdlib/
  libSingular/ntl/glpk/highs/...).
- Two MSVC-specific fixes found and applied:
  1. conda `Library/include/pthread_compat.h` redefines `pid_t` as
     `__int64`, while CPython 3.13/3.14 `pyconfig.h` defines `pid_t` as
     `int`; patched the header with a `SAGE_PID_T_INT` switch and pass
     `-Dc_args=-DSAGE_PID_T_INT -Dcpp_args=-DSAGE_PID_T_INT`;
  2. configure must include `-Db_ndebug=if-release` (meson-python passes
     it for editable installs); without it vendored bliss asserts on a
     missing field.
- cp313 compile is running (`[740/1270]` targets at the time of writing,
  no errors); cp314 is configured and will compile after cp313.

## Next steps
1. finish cp313/cp314 compile, fix remaining MSVC/Python-version issues;
2. rebuild the three LinBox modules for each new ABI with clang-cl
   (same manual procedure as cp312) and copy into the install stage;
3. `meson install --destdir` per ABI, build wheels with
   `tools/wheel/build_mega_wheel.py` adapted for cp313/cp314 (same
   bundled GAP runtime, DLLs, metadata relocation);
4. validate in clean venvs (import, factor, matrix, groups, GAP packages);
5. publish to GitHub Release and update WHEEL_VERSIONS/T93/README.
