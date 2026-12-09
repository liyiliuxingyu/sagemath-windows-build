# Remaining issues survey (native Windows Sage 10.10 port)

Date: 2026-12-09.  Follow-up to T91 (GAP fixed).  A sweep of the doctest
baseline, the GAP interface, and the optional-capability matrix was run to
list what still needs work.

## Fixed during this sweep

### F1. Multi-modular CRT truncation on LLP64 (Windows 64-bit)
- **Symptom**: `Matrix_cyclo_dense.charpoly()` returned garbage coefficients
  for cyclotomic fields (e.g. `(1257966803*zeta4 + 1257966804)*x^2 + ...`
  instead of `x^2 + 1`), so `Matrix.is_diagonalizable()` returned `False` and
  the `matrix2.pyx` doctest aborted.
- **Root cause**: `sage/arith/multi_modular.pyx` converted `mod_int`
  (64-bit, see `sage/ext/mod_int.h`) to GMP values via `mpz_set_si` /
  `mpz_init_set_si`, whose C `long` argument is only 32-bit on Windows.
  Moduli above 2^31 (the multimodular code uses primes near
  `MAX_MODULUS = 3037000498`) were sign-truncated, corrupting the CRT product.
- **Fix**: new inline helper `_mpz_set_mod_int` using `mpz_import` with the
  full 8-byte `mod_int`, used at all six conversion points in
  `multi_modular.pyx`.
- **Verified**: `MultiModularBasis([3037000493]).prod()` is now
  `3037000493`; `matrix(CyclotomicField(4), [[0,1],[-1,0]]).charpoly()` is
  `x^2 + 1` and `is_diagonalizable()` is `True`;
  `sage -t src/sage/arith/multi_modular.pyx` passes (134 tests).

### F2. GAP interface (T91 follow-up)
- `sage -t src/sage/interfaces/gap.py` now **passes all 198 tests**
  (previously 9 failures in the T33/T35 era).

## Remaining issues, by category

### A. Platform limitation: `cysignals.alarm` is not available
- `import cysignals.alarm` fails on this Windows build (the module is not
  part of the installed cysignals package; it relies on POSIX `alarm`).
- `sage.doctest.util.ensure_interruptible_after` imports it, so ~30 doctest
  files fail at their interruptibility tests (e.g. `matrix2.pyx:3464`).
- Options: (1) port `cysignals.alarm` using a Windows timer + cysignals
  interrupt machinery; (2) mark those doctests `# not tested` as a documented
  platform limitation; (3) accept them in the baseline.

### B. Missing native C++ matrix modules (no FFLAS/LinBox)
- `sage.matrix.matrix_rational_sparse` and
  `sage.matrix.matrix_modn_dense_double` are missing (their meson targets
  depend on FFLAS-FFPACK / LinBox, which are not built on this port).
- Consequences: `Matrix.right_kernel_matrix(algorithm='linbox')` and
  `Matrix._change_implementation` doctests fail with `AttributeError` /
  class mismatch.
- Options: build FFLAS-FFPACK + LinBox (large task), or mark the affected
  doctests as unsupported.

### C. Environment/version differences (small doctest mismatches)
- `matrix0.pyx`: hash-value doctests (`hash(m) in [hash32, hash64]`) and
  `_change_implementation` (expects the absent double-precision class).
- `matrix2.pyx`: `right_kernel(algorithm='padic')` returns the same basis
  with opposite signs (LLL implementation difference).
- `complex_arb.pyx`: arbitrary-precision root isolation returns roots where
  the doctest expects an error (Arb version behaviour).
- `finite_field_ntl_gf2e.py`: `modulus()` returns a different (valid)
  primitive polynomial (NTL/FLINT implementation choice).
- `integer.pyx`: exception chaining formatting differs (Python 3.12 /
  cypari2 traceback text).
- Function-field files (`divisor.py`, `function_field_polymod.py`,
  `ideal_polymod.py`, `order_polymod.py`, `place_*.py`): place ordering /
  normalization differences from PARI/FLINT versions.
- Options: update the affected doctest expectations (documenting them as
  version differences), or pin the relevant dependency versions.

### D. LLP64 / large-characteristic limitations (documented)
- `GF(p^n)` for `p > 2^32`, `element_pari_ffelt`, `finite_field_base`,
  `polynomial_zmod_flint` above the FLINT 32-bit modulus limit, and related
  NTL-dependent paths remain unsupported (no 64-bit NTL wrapper on this
  native build).  These are documented limitations (LIMITATIONS.md).

### E. Heavy doctest files that time out on this machine
- `matrix_cyclo_dense.pyx`, `asymptotics_multivariate_generating_functions.py`,
  `function_field.py`, `jacobian_hess.py`, `jacobian_khuri_makdisi.py`
  exceeded 900 s on the 4 GB test machine; not defects, just runtime.

### F. Optional dependencies / capabilities absent (25)
- External backends and programs are absent by design: `magma`, `maple`,
  `mathematica`, `matlab`, `macaulay2`, `octave`, `scilab`, `fricas`,
  `giac`, `regina`, `khoca`, `csdp`, `flatter`, `brial`, `cplex`, `gurobi`,
  `rpy2`, `ptyprocess`, `jupymake`, `rankwidth`,
  `sage_numerical_backends_coin`, `sage.libs.giac`, `32_bit`,
  `gap_package_atlasrep`, `gap_package_hap`.
- `atlasrep` stays blocked because its `orb` kernel module cannot load with
  the MSVC GAP kernel; `hap` is not available for this GAP tree.  Pure GAP
  packages (including Gauss) work through the fixed libgap interface.

## Suggested next steps (priority order)
1. Decide on `cysignals.alarm`: port it or mark the ~30 interruptibility
   doctests as a documented Windows limitation (cheapest, removes many
   failures).
2. Update the doctest expectations for pure ordering/sign/format differences
   (function fields, padic kernel, NTL modulus, Python-3.12 tracebacks) and
   record them as version differences.
3. Evaluate building FFLAS-FFPACK + LinBox natively to restore
   `matrix_rational_sparse` / `matrix_modn_dense_double` (largest effort).
4. Keep the large-characteristic and GAP-compiled-module limitations as
   documented (no further work expected in this port).
