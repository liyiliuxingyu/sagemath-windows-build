## 117. Round 12: T72/T78/T80/T85 results; T84 regression rerunning

### T78 - optional-library re-screening complete (subagent libs-scout)
- 8 features newly present: benzene, buckygen, plantri, rubiks (MSVC 2019
  builds of upstream sources installed as exes in sage-dev\Scripts),
  sloane_database (OEIS stripped.gz+names.gz in ~/.sage/db/sloane), rpy2,
  mathics, kenzo (kenzo.fasc built with ECL/ASDF; KENZO_FAS added to
  env_sage_dev.bat).
- 25 still absent, grouped with reasons: commercial (magma/maple/mathematica/
  matlab); need sagelib rebuild or separate SPKG (brial, rankwidth,
  sage.libs.linbox, sage.libs.giac, sage_numerical_backends_coin, cplex,
  gurobi); GAP ABI block (gap_package_atlasrep/hap); 64-bit/POSIX
  (32_bit, ptyprocess); no Windows artifact (flatter, jupymake, regina,
  khoca, macaulay2); heavy follow-ups (csdp, fricas, giac, octave, scilab).
- Bilingual report: T78_OPTIONAL_LIBS.md / .zh-CN.md (indexed).  Capability
  matrix rebuild was deferred until the regression run finishes (the driver
  must run serially).

### T80 - portable bundle complete (see section 116)

### T72/T85 - large-modulus platform conclusion
- An attempted 64-bit cparent change changed the cdef-class layout of
  Polynomial_zmod_flint and crashed other modules; it was reverted and
  polynomial_zmod_flint/fraction_field_FpT/matrix_modn_dense_flint were
  rebuilt with the original layout.
- Python-level selection of NTL for moduli > 2^32 was also reverted: the
  NTL large-modulus ZZ_p path crashes in this build (verified with
  PolynomialRing(Integers(5*2^64))).
- Conclusion: on native Windows, polynomial rings / finite fields with
  characteristic or modulus above 2^32 are unsupported (FLINT cparent is
  cdef unsigned long = 32-bit; NTL path crashes).  Documented in
  LIMITATIONS (EN+zh) and the affected files were added to
  doctest_baseline_expected.json (31 expected entries now).
- Small-characteristic finite-field doctests continue to work; gftables and
  the GF(2^e) matrix fallback fixes are unaffected.

### T84 - regression rerun
- Restarted with --timeout 300 for the 25 still-failing files from the
  earlier crashed list; the 3 fixed files (echelon_matrix, derivations,
  derivations_polymod) are already ok and skipped.
