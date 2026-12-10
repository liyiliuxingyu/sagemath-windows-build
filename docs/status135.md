## 135. FFLAS-FFPACK / LinBox native port: headers compile with clang-cl

### Findings
- FFLAS-FFPACK 2.5.0 is header-only outside tests/examples/benchmarks.
- LinBox 1.7 needs only 5 compiled sources (diophantine-solver, dummy,
  mersenne-twister, debug, error); everything else is headers/inline.
- After patching, **clang-cl (MSVC ABI) compiles both header sets with 0
  errors** (FFLAS test; LinBox smoke test with dense/sparse/solutions/
  rational-solver headers, `/std:c++14`). The MSVC `cl` compiler cannot
  compile the LinBox headers (alternative tokens, template specialization
  issues) and still fails Givaro `Modular<RNSIntegerMod>` instantiation.

### Work done
- Staged `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\fflas-msvc\include\fflas-ffpack` and
  `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\linbox-msvc\include\linbox`.
- FFLAS patches: native `config.h`, full reference CBLAS shim in
  `config-blas.h` (no BLAS library needed), `_aligned_malloc` in
  align-allocator, MSVC-compatible `paladin/parallel.h` sequential macros,
  `rns-double.inl` GNU-variadic block replaced by plain loops.
- Givaro patches: `recint/rmdefine.h` `MG_DEFAULT` fallback,
  `modular-implem.h` includes `givarcategory.h`, shim `pid_t` unified to
  `__int64` on x64 (`sys/resource.h`, `sys/time.h`, `unistd.h`).
- LinBox patches: native `config.h` with `__LINBOX_SIZEOF_*` and
  FLINT/MPFR/NTL enabled, no POSIX/pthread/IML/OCL/MPI.
- Staging is reproducible with `fflas_linbox_msvc_setup.py`; full details in
  `FFLAS_LINBOX_PORT_PROGRESS.md` / `.zh-CN.md`.

### Next steps
1. Build `liblinbox.lib` from the 5 `.C` sources with clang-cl and validate.
2. Build the LinBox-dependent extension modules (`sage.libs.linbox`
   bindings, `matrix_rational_sparse`, `matrix_modn_dense_double`) with
   Cython + clang-cl (MANUAL pyd install, T77-style) or switch those meson
   targets to clang-cl.
3. Re-enable the matrix modules and run their doctests; then broader
   matrix/LinBox regression and docs.
