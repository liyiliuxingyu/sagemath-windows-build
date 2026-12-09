# T88 - remaining access violations fixed (NTL fallback)

English original. Chinese translation: [T88_AV_FIXES.zh-CN.md](T88_AV_FIXES.zh-CN.md).

The 10 remaining crash-av files shared one root cause: **the NTL polynomial
implementations are unusable in this native-Windows build** (the ZZ_p/ZZ_pX
wrappers crash with an access violation as soon as coefficients are
constructed - the same defect that made bernoulli_mod_p crash in T87).

## Crash chain
- `PolynomialRing(GF(p), 'x')` (or `PolynomialRing(Zmod(N), 'x')`) selected
  the NTL element class (`Polynomial_dense_mod_p`, `Polynomial_dense_modn_ntl_*`, ...)
- during ring initialisation `_coerce_map_from_base_ring()` calls `gen()`,
  which constructs the first NTL polynomial -> AV (0xC0000005).
- any code path that creates such a ring crashed:
  - `FiniteFieldElement.minpoly_over()` / `minpoly()`
  - `DrinfeldModule(...)` (builds a minimal polynomial over the base field)
  - `PolynomialRing(Integers(huge_modulus), 'x')`

## Fixes (port-local patches)
1. `polynomial_ring_constructor._single_variate`: on Windows, an explicit
   `implementation='NTL'` is redirected to the default (FLINT/generic).
2. `polynomial_ring.PolynomialRing_dense_mod_n.__init__`: on Windows the NTL
   element classes are skipped, so huge-modulus polynomial rings fall back to
   the generic element class instead of crashing.
3. `polynomial_zmod_flint.Polynomial_zmod_flint.minpoly_mod`: no longer
   creates an NTL ring; it computes the minimal polynomial of the residue
   class with linear algebra over the prime field (verified against the
   documented example `x^3 + 34*x^2 + 125*x + 95`).

## Verification
- `(x^5 - 3).minpoly_mod(x^3 + 5*x - 1)` = documented value.
- `GF(101^2).gen().minpoly_over(GF(101))` works; the power case returns the
  documented `x^2 + 95*x + 1`.
- `DrinfeldModule(GF(11)['T'], [z, 0, 0, 1])` constructs successfully.
- `PolynomialRing(Zmod(668-bit prime product), 'x')` constructs (generic).
- Doctest rerun of all 10 crash-av files (tag t88) is in t88_regression.log.
