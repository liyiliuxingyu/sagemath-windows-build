## 134. Remaining-issues sweep + multi-modular LLP64 fix

### Fixed: multi-modular CRT truncation on Windows (LLP64)
- `sage/arith/multi_modular.pyx` converted `mod_int` (64-bit) to GMP with
  `mpz_set_si`/`mpz_init_set_si` (32-bit C `long` on Windows), corrupting
  CRT products for moduli > 2^31 (the multimodular code uses primes near
  3037000498).
- Added `_mpz_set_mod_int` (mpz_import of the full 8-byte `mod_int`) and
  replaced all six conversion sites.
- Verified: `MultiModularBasis([3037000493]).prod() == 3037000493`;
  `matrix(CyclotomicField(4), [[0,1],[-1,0]]).charpoly() == x^2 + 1`,
  `is_diagonalizable() == True`; `sage -t src/sage/arith/multi_modular.pyx`
  passes (134 tests); full CI PASS after the fix.
- GAP follow-up: `sage -t src/sage/interfaces/gap.py` passes all 198 tests.

### Survey results (see SURVEY_REMAINING_ISSUES.md for details)
- cysignals.alarm missing on Windows -> ~30 doctest files fail at
  interruptibility tests (platform limitation; port it or mark tests).
- Missing `matrix_rational_sparse` / `matrix_modn_dense_double` because
  FFLAS/LinBox are not built (linbox right-kernel and
  `_change_implementation` doctests fail).
- Version/ordering differences: matrix hash tests, padic kernel basis signs,
  Arb root isolation, NTL gf2e modulus, exception-chaining format, function
  field place ordering.
- Documented LLPP64 large-characteristic limits unchanged; 25 optional
  capabilities absent by design; 5 heavy doctest files exceed 900 s.
