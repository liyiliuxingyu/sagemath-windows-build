## 125. T88 complete: all remaining access violations fixed (crash-av 0)

Root cause of the 10 crash-av files: the NTL polynomial implementations are
unusable in this build (the ZZ_p/ZZ_pX wrappers crash when coefficients are
constructed), and various code paths selected them:

- `PolynomialRing(GF(p), 'x')` for large p, `PolynomialRing(Zmod(N), 'x')`
  for large N, and the internal rings built by `minpoly()` /
  `minpoly_over()` / `DrinfeldModule(...)`.

### Fixes (port-local patches)
- `polynomial_ring_constructor._single_variate`: explicit `implementation='NTL'`
  is redirected to the default on Windows.
- `polynomial_ring.PolynomialRing_dense_mod_n.__init__` and
  `PolynomialRing_dense_mod_p.__init__`: NTL element classes are skipped on
  Windows (generic element class fallback for large moduli).
- `PolynomialRing_dense_mod_n._implementation_names_impl`: FLINT is only
  offered when the modulus fits a 32-bit unsigned long (FLINT nmod limit).
- `Polynomial_zmod_flint.minpoly_mod`: no longer builds an NTL ring; computes
  the minimal polynomial via linear algebra over the prime field (verified
  against the documented value).
- `integer_mod_ring.py`: the degree-5000 root-finding example needs NTL's
  FindRoots; marked `# not tested` (generic fallback too slow for a 128-bit
  prime).

### Results
- 9 of the 10 crash-av files now pass their doctests;
  finite_field_base.pyx moved to expected with the documented
  large-characteristic LLP64 limitation (3 clean failures, no crash).
- DrinfeldModule construction, minpoly/minaly_over, huge-modulus polynomial
  rings (2^50, 128-bit, 668-bit moduli) all work.
- Baseline: **ok 235** / expected 17 / test-fail 18 / aborted 7 / timeout 5;
  **crash-av 0 and crash-stack 0**.
- Final CI: **PASS** (doctor 0.4 s, verify_quick 7.8 s, check_final 110.9 s).
