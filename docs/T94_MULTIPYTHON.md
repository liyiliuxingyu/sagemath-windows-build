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
- CPython 3.13.17 at `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\py313`; CPython 3.14.11 at `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\py314`
  (official installers; headers/libs/pip).
- Build venvs `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\venv313`, `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\venv314`.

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
   `-Dpari_prefix=.../Library -Dpari_datadir=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\pari-share`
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

## Full variants (with Cremona database and all bundled packages)

Because the full wheels exceed GitHub's 2 GB per-asset limit, they are
published as split 7-Zip archives in the same release:

| archive | Python | parts | SHA-256 (each part) |
|---|---|---|---|
| `sagemath-10.10-cp312-full.7z.001/.002` | 3.12 | 1500.0 + 763.9 MiB | `34ea83afe7d051918f87f02cd1595b0237fe84f3333755c1f1454384f45b1b45` / `559a04eabdbed9471833b51daa4b497bb14198614618279b9750eb4a8bc21e9f` |
| `sagemath-10.10-cp313-full.7z.001/.002` | 3.13.17 | 1500 + 440 MiB | `d29b1b0b44efd60fdb224019c7fbed69030ef4fb236ef0a41328eacc2b5bb3fe` / `00bb3829337c3f4d2f482f9809ea247d7bef839c2623001e8d5b49680ca0eaac` |
| `sagemath-10.10-cp314-full.7z.001/.002` | 3.14.11 | 1500 + 411 MiB | `60d05a7e712e99bdc465440dc0b2f0fd5fe7ce67fd2d28f247d30c33648b28da` / `ee26945784575cd7481d8fff4fc841ae67ffb2044da9b680dc2618146e0c4f4c` |

The full wheels are: cp312 2264 MiB, cp313 1940.4 MB
(SHA-256 `1ed13dbcc909e990dbc496c90d51766f915a4c5705e6068a1372a8d912da51f7`),
cp314 1910.9 MB (SHA-256 `219796ee5770e0e15ae9474349002a15970bfaa4ac02d78a8f9525f86238fe6b`).

Extract and install:

    7z x sagemath-10.10-cp313-full.7z.001
    python -m venv C:\SageEnv
    C:\SageEnv\Scripts\pip install --no-deps sagemath-10.10-cp313-cp313-win_amd64.whl

Validation (fresh venvs, minimal PATH): both cp313 and cp314 full wheels
passed the functional test (import, factorization, polynomial, matrix, groups,
GAP 4.16.1 with GAPDoc/SmallGrp/guava, PARI, numpy/scipy) **and** the Cremona
database check `CremonaDatabase().curves(11)` returned 1 curve
(`CREMONA_RC=0`).
