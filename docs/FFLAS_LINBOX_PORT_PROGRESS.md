# FFLAS-FFPACK / LinBox native port - progress report

Date: 2026-12-09.  Work item C from the remaining-issues survey: build
FFLAS-FFPACK and LinBox natively (MSVC ABI) to restore
`matrix_rational_sparse`, `matrix_modn_dense_double` and LinBox-based
algorithms (`right_kernel(algorithm='linbox')`, ...).

## Key findings
- Sources were already downloaded in `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\linalg-src`
  (fflas-ffpack-2.5.0, linbox-1.7.0, givaro-4.2.0).
- **FFLAS-FFPACK 2.5.0 is header-only** outside tests/examples/benchmarks;
  no compiled library is needed for the Sage use cases.
- **LinBox 1.7 needs only 5 compiled sources** outside tests/benches:
  `linbox/algorithms/diophantine-solver.C`, `linbox/dummy.C`,
  `linbox/randiter/mersenne-twister.C`, `linbox/util/debug.C`,
  `linbox/util/error.C`; everything else is headers/inline templates.
- **clang-cl (MSVC ABI) can compile both header sets after patching**;
  the MSVC `cl` compiler cannot (strict two-phase/template instantiation
  and alternative-token issues).

## What was done (working trees)
### FFLAS-FFPACK: `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\fflas-msvc\include\fflas-ffpack`
Patches applied (reproducible staging script:
`D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\fflas_linbox_msvc_setup.py`):
1. `config.h`: native Windows config (C++11, int128, little endian; no
   BLAS/LAPACK/pthreads).
2. `config-blas.h`: complete reference CBLAS shim (float/double
   copy/scal/axpy/dot/gemm/gemv/ger/syrk/trsm) so no BLAS library is
   required.
3. `utils/align-allocator.h`: `_aligned_malloc`/`_aligned_free` on MSVC.
4. `paladin/parallel.h`: sequential macro block rewritten with
   `...`/`__VA_ARGS__` instead of GNU `Args...`; `RETURNPARAM` patched.
5. `field/rns-double.inl`: the `PARFOR1D` block containing `#ifdef` inside
   macro arguments replaced by plain loops.
6. Givaro headers: `recint/rmdefine.h` fallback `MG_DEFAULT`;
   `modular-implem.h` includes `givaro/givcategory.h`; the Givaro shim
   `pid_t` typedefs unified to `__int64` on x64 (matches winpthreads).
Result: `fflas_test1.cpp` (all FFLAS headers) compiles with **clang-cl,
0 errors**; `cl` still fails on Givaro `Modular<RNSIntegerMod>` eager
template instantiation.

### LinBox: `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\linbox-msvc\include\linbox`
- Headers staged from `linbox-1.7.0/linbox`.
- `config.h` rewritten for the native build (C++11, int128, little endian,
  FLINT/MPFR/NTL enabled, no pthreads/IML/OCL/MPI; `__LINBOX_SIZEOF_*`
  macros added: long = 4, size_t/void* = 8, ...).
- Smoke test including `<linbox/matrix/dense-matrix.h>`, `sparse-matrix.h`,
  `solutions/{rank,solve,det}.h`, `algorithms/rational-solver.h` compiles
  with **clang-cl `/std:c++14`, 0 errors**.
- `cl` fails on this header set (43 errors: alternative tokens `and`/`or`,
  partial-specialization problems in `polynomial-matrix.h`, ...).

## Next steps (plan)
1. Build `liblinbox.lib` from the five `.C` sources with clang-cl
   (`/std:c++14`), link a small rank/solve test to validate the library.
2. Decide integration strategy for LinBox-dependent extension modules:
   the project compiler is `cl`, so either
   (a) build `sage.libs.linbox` bindings + `matrix_rational_sparse` +
       `matrix_modn_dense_double` manually with Cython + clang-cl and
       install the resulting pyds (same approach used for the native GAP
       modules in T77), or
   (b) switch the Sage C++ build for those targets to clang-cl (larger
       meson change).
3. Re-enable the two matrix modules in `src/sage/matrix/meson.build` (or
   install the manual pyds), then run their doctests:
   `matrix_rational_sparse.pyx`, `matrix_modn_dense_double.pyx`,
   `matrix2.pyx` (`right_kernel(algorithm='linbox')`), `matrix0.pyx`
   (`_change_implementation`).
4. Run the broader matrix/linbox regression and update baseline/docs.

## Risks / notes
- MSVC `cl` cannot compile the LinBox header set; those modules must be
  built with clang-cl (MSVC ABI-compatible with the rest of the build).
- The Givaro shim `pid_t` change is environment state (documented above).
- `matrix_integer_dense` etc. currently use the FLINT-only fallbacks; they
  can be revisited after the manual LinBox build works.
