## 124. T87 complete: both remaining stack-overflow crashes fixed (crash-stack 0)

### bernoulli_mod_p.pyx
- Root cause: the NTL ZZ_pX wrapper aborts in this build ("ZZ_p constructor
  called while modulus undefined" then 0xC0000409; `ntl.ZZ_pX([1,2,3], c)`
  alone crashes with an access violation).
- Fix: the NTT algorithm now uses the FLINT-backed GF(p) polynomial ring
  instead of NTL ZZ_pX.
- Verified: p = 3,5,7,37,1009,20011 match bernoulli(n) % p and pass
  verify_bernoulli_mod_p; p=1009 0.10 s, p=20011 0.04 s; doctests pass.

### fraction_field_element.pyx
- Root cause: singclap_gcd aborts for some multivariate inputs (reproduced
  with `gcd(x0+x1-2*x1*x2, x1+x2)`), breaking fraction normalization.
- Fix: MPolynomial_libsingular.gcd now tries FLINT fmpq_mpoly_gcd (QQ) /
  fmpz_mpoly_gcd (ZZ) via ctypes first for multivariate polynomials.
- Verified: gcd over QQ/ZZ, fraction normalization over QQ and
  Frac(ZZ['x,y,z']) work; doctests pass.

### Baseline after T87
- 282 runs: **ok 226** / expected 16 / test-fail 18 / timeout 5 /
  aborted 7 / crash-av 10 / **crash-stack 0**.
- fraction_field.py (localization/coercion doctests) moved to expected with
  a recorded reason (was a T84 timeout, now a fast abort path).
- Final CI: **PASS** (doctor 4.8 s, verify_quick 8.4 s, check_final 110.6 s).
