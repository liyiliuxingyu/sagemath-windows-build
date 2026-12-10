# T94 - Multi-ABI wheels (CPython 3.12 / 3.13 / 3.14) - COMPLETED

Date: 2026-12-10.

## Result
Three self-contained native Windows wheels are published in the release
**wheel-multiabi-2026-12-10**:
https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/wheel-multiabi-2026-12-10

| wheel | Python | size | SHA-256 |
|---|---|---|---|
| `sagemath-10.10-cp312-cp312-win_amd64.whl` | 3.12 (existing cp312 port) | 1857 MiB | `ab548c3b81d3cbc46a92eb451ad082c44fddad796946a94413dae1086d8f0f0c` |
| `sagemath-10.10-cp313-cp313-win_amd64.whl` | 3.13.17 | 1649.9 MB | `22d63909f83c87598d057ddf814bd6122f6364cfa8bc513c6613a2672a464973` |
| `sagemath-10.10-cp314-cp314-win_amd64.whl` | 3.14.11 | 1618.6 MB | `e9daa85102c2cf7e8725b5c4240a96b77a95732336de06f1087488c291e865dd` |

Each wheel contains SageMath 10.10, the Python dependency packages for its
ABI, the runtime DLLs, share data and the complete GAP 4.16.1 runtime with the
optional package collection.

## Build
### Python toolchains
- CPython 3.13.17 at `D:\sn\py313`; CPython 3.14.11 at `D:\sn\py314`
  (official installers; headers/libs/pip).
- Build venvs `D:\sn\venv313`, `D:\sn\venv314`.

### Python dependencies (per ABI)
- numpy 2.5.5, scipy 1.18.1, gmpy2 2.3.2 (Windows wheels),
- cysignals 1.13.1, memory_allocator 0.2.1 (Windows wheels),
- conway-polynomials, primecountpy, sympy/mpmath/networkx/six/jinja2/cython/
  meson/meson-python/pkgconfig/ipython etc. via pip,
- cypari2 2.2.9 built from sdist against conda PARI 2.17.3 for cp313 and cp314.
- fpylll / pplpy have no Windows builds for these ABIs; verified that
  `from sage.all import *` works without them (optional features only).

### Sage build
- `meson setup build/cp313` / `build/cp314` (516 targets) with the existing
  conda C libraries (gmp/mpfr/flint/m4ri/gsl/gdlib/libSingular/ntl/glpk/...).
- 566 extension modules per ABI; the three manual clang-cl LinBox modules
  (`matrix_modn_dense_float`, `matrix_modn_dense_double`,
  `matrix_rational_sparse`) rebuilt per ABI (569 pyds installed in total).

### Fixes required for the new ABIs
1. `pid_t` conflict: conda `pthread_compat.h` defines `__int64 pid_t` while
   CPython 3.13/3.14 `pyconfig.h` defines `int pid_t`; added a
   `SAGE_PID_T_INT` switch to the header and to the Givaro shim headers and
   pass `-Dc_args=-DSAGE_PID_T_INT -Dcpp_args=-DSAGE_PID_T_INT`.
2. `-Db_ndebug=if-release` is required (meson-python passes it); without it
   vendored bliss asserts a non-existent field.
3. `import cypari2` must work at configure time; libpari.dll is not found via
   PATH on Python >=3.8, so a build-time `sitecustomize.py` in the venvs
   calls `os.add_dll_directory` for the conda env.
4. `pari/paricast.h` defines a `coeff` macro conflicting with
   `NTL::coeff`; `src/sage/libs/ntl/ntlwrap_impl.h` now `#undef coeff`.
5. cypari2 2.2.9 sdist needs MSVC fixes (`-v` compiler checks removed) and
   `-Dpari_prefix=.../Library -Dpari_datadir=D:\sn\pari-share`
   (`pari.desc` from the conda package + galdata/ell/sea data).

## Validation (clean venvs, minimal PATH, no SAGE_* variables)
`pip install --no-deps` of each new wheel, then:
- `from sage.all import *` -> SageMath 10.10;
- factorization, polynomial factorization, `matrix(GF(7))` det, `sin(pi/3)`;
- `SymmetricGroup(5).order()` -> 120; `GF(2**8)`; sparse rational det/rank;
- GAP 4.16.1 with `GAPDoc`, `SmallGrp`, `guava` loading;
- `pari('zeta(2)')`; numpy/scipy import.
All checks passed for cp313 and cp314.

## Notes
- pip prints `RECORD line has more than three elements` warnings for GAP
  package files containing commas; installation completes and works.
- First import compiles Python bytecode and takes several minutes;
  subsequent imports are faster.
- Files named in `docs/WHEEL_VERSIONS.md`: 3.7-3.11 unsupported upstream,
  3.15 excluded by Sage 10.10 metadata.
