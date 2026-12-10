# T92 - Native FFLAS-FFPACK / LinBox modules (completed)

Date: 2026-12-09.  Completes the FFLAS/LinBox native port started in the
remaining-issues survey (option C).

## What was built
### FFLAS-FFPACK 2.5.0 (header-only)
- `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\fflas-msvc\include\fflas-ffpack` staged from
  `linalg-src/fflas-ffpack-2.5.0`; patches: native `config.h`, complete
  reference CBLAS shim in `config-blas.h` (no BLAS library required),
  MSVC-compatible `paladin/parallel.h` macros, `_aligned_malloc` in
  `utils/align-allocator.h`, GNU-variadic `PARFOR1D` block in
  `field/rns-double.inl` replaced by plain loops.

### LinBox 1.7.0 (headers + 5 sources)
- `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\linbox-msvc\include\linbox` staged from
  `linalg-src/linbox-1.7.0/linbox`; native `config.h` with
  `__LINBOX_SIZEOF_*`, FLINT/MPFR/NTL enabled, no POSIX/pthread/IML/OCL.
- `liblinbox.lib` built from the five library sources
  (`linbox/util/error.C`, `linbox/util/debug.C`, `linbox/dummy.C`,
  `linbox/randiter/mersenne-twister.C`,
  `linbox/algorithms/diophantine-solver.C`) with clang-cl.
- Givaro/shim adjustments: `recint/rmdefine.h` `MG_DEFAULT` fallback,
  `modular-implem.h` includes `givaro/givcategory.h`, `pid_t` unified to
  `__int64` on x64 in the Givaro shim; stub `omp.h`; `_udiv128` intrinsic
  shim for clang-cl (FLINT headers).

### Sage modules (built manually with Cython + clang-cl)
Because the meson project compiler `cl` cannot compile the LinBox headers,
the three LinBox-dependent extension modules are built manually with
clang-cl (MSVC ABI) and registered in the meson-python editable install
plan:
- `sage.matrix.matrix_modn_dense_float`
- `sage.matrix.matrix_modn_dense_double`
- `sage.matrix.matrix_rational_sparse`

Reproducible scripts:
- `build_linbox_native.bat` (headers -> liblinbox -> Cython -> clang-cl ->
  copy pyds into `build/cp312/src/sage/matrix`)
- `patch_install_plan_linbox.py` (register modules in
  `build/cp312/meson-info/intro-install_plan.json`; re-run after a meson
  reconfigure)
- `fflas_linbox_msvc_setup.py` (stage/adapt the header trees)
- `run_verify.bat` now re-applies the install-plan registration.

## Sage-side changes
- `src/sage/matrix/matrix_space.py`:
  - restored the upstream `implementation.startswith('linbox')` branch
    (`linbox`, `linbox-float`, `linbox-double`);
  - restored the upstream default implementation selection for
    `Z/N` matrices (FLINT for small dimensions, LinBox float/double for
    larger ones).
- All other port fallbacks stay in place where LinBox is not needed.

## Validation
- `matrix_modn_dense_float.pyx`: **all 35 doctests pass**.
- `matrix_modn_dense_double.pyx`: **all 41 doctests pass**.
- `matrix_rational_sparse.pyx`: **all 102 doctests pass**.
- `matrix_space.py`: 475 tests, **3 remaining failures** - all from the
  pre-existing port limitation that disables the m4rie-backed
  `Matrix_gf2e_dense` (`SAGE_ENABLE_GF2E_DENSE` patch); the LinBox-related
  expectations now pass (modn float/double defaults and explicit
  `implementation='linbox'`).
- `matrix0.pyx`: 990 tests, 2 remaining failures (`__hash__` value
  differences, pre-existing environment/version difference); the
  `_change_implementation` expectation now passes.
- Full CI: **PASS** (doctor / verify_quick / check_final 93.4 s).
- `sage.all` and matrix operations verified; MatrixSpace(QQ, sparse=True)
  now returns `Matrix_rational_sparse` (det/rank correct).

## Remaining known limitations (pre-existing, not LinBox)
- m4rie-backed `Matrix_gf2e_dense` remains opt-in
  (`SAGE_ENABLE_GF2E_DENSE=1`) due to native m4rie crashes; so
  `matrix_space.py` has 3 gf2e-related failures.
- Matrix `__hash__` doctest differences (environment/version).
- `cysignals.alarm` missing on Windows (interruptibility doctests).
