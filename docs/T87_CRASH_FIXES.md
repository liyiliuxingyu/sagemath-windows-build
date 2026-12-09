# T87 - remaining stack-overflow crashes fixed (bernoulli_mod_p, fraction_field_element)

English original. Chinese translation: [T87_CRASH_FIXES.zh-CN.md](T87_CRASH_FIXES.zh-CN.md).

After T84 the two remaining 0xC0000409 crash files were bernoulli_mod_p.pyx
and fraction_field_element.pyx.  Both are now fixed and pass their doctests.

## bernoulli_mod_p.pyx - NTL ZZ_pX replaced by FLINT
- Reproduction: `bernoulli_mod_p(5)` printed NTL's
  "ZZ_p constructor called while modulus undefined" and terminated with
  0xC0000409.  The NTL ZZ_pX wrapper is unstable in this conda/MSVC build
  (`ntl.ZZ_pX([1,2,3], c)` itself crashes with an access violation).
- Fix (port-local patch): the O(p log p) NTT algorithm now builds G(X), J(X)
  as polynomials over GF(p) in the FLINT-backed Sage polynomial ring instead
  of NTL ZZ_pX.
- Verified: p = 3,5,7,37,1009,20011 all match `bernoulli(n) % p` and pass
  `verify_bernoulli_mod_p`; p = 1009 takes 0.10 s, p = 20011 takes 0.04 s;
  bernoulli_mod_p.pyx doctests: **All tests passed**.

## fraction_field_element.pyx - FLINT gcd fallback
- Reproduction: `f / (x[1] + x[2])` for multivariate polynomials over QQ
  aborted (SIGABRT/0xC0000409) inside `singclap_gcd` during fraction
  normalization; `gcd(x0+x1-2*x1*x2, x1+x2)` alone also aborted.
- Fix (port-local patch): `MPolynomial_libsingular.gcd` now tries FLINT
  `fmpq_mpoly_gcd` (over QQ) and `fmpz_mpoly_gcd` (over ZZ) first for
  multivariate polynomials, via ctypes; falls back to singclap_gcd otherwise.
- Verified: gcd over QQ/ZZ, fraction normalization over QQ and
  Frac(ZZ['x,y,z']) all work; fraction_field_element.pyx doctests:
  **All tests passed**.

## Files
- src/sage/rings/bernoulli_mod_p.pyx
- src/sage/rings/polynomial/multi_polynomial_libsingular.pyx
  (new helpers _flint_gcd_qq / _flint_gcd_zz)
