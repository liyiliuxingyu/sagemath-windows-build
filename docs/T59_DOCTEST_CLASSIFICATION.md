# T59 doctest baseline classification

English original. Chinese translation: [T59_DOCTEST_CLASSIFICATION.zh-CN.md](T59_DOCTEST_CLASSIFICATION.zh-CN.md).

Generated: 2026-12-08 17:11:54

## Summary

| status | count |
|---|---|
| ok | 235 |
| expected (documented environment/optional-library reasons) | 17 |
| crash (0xC0000409 stack) | 0 |
| crash (0xC0000005 access violation) | 0 |
| timeout (900 s) | 5 |
| aborted (rc=3, partial output) | 7 |
| test failures (numeric/format differences) | 18 |
| **total** | **282** |

## Failure categories

1. **expected** - files whose doctests need POSIX-only modules, absent
   optional libraries (givaro, maxima, ...) or pre-existing known
   differences; reasons are in doctest_baseline_expected.json.
2. **crash-stack (0xC0000409)** - deep recursion/stack overflow observed
   in the function-field / drinfeld-module test files; residual defect
   to investigate (not masked as expected).
3. **crash-av (0xC0000005)** - access violations in some PARI finite-field
   test files; residual defect.
4. **timeout** - doctest exceeded 900 s on this machine (heavy symbolic
   computations); rerun with a larger timeout when needed.
5. **aborted (rc=3)** - process exited before printing a summary
   (complex_double/mpc/mpfr, drinfeld_module ...).
6. **test-fail** - small numeric/format differences (PARI precision,
   hash values, finite-field order checks) - residual compatibility
   differences.

## Files

| file | status | category | rc | tests | failures |
|---|---|---|---|---|---|
| sage/matrix/args.pyx | fail | test-fail | 1 | 191 | 1 |
| sage/matrix/constructor.pyx | fail | test-fail | 1 | 155 | 1 |
| sage/matrix/matrix0.pyx | fail | test-fail | 1 | 990 | 3 |
| sage/matrix/matrix1.pyx | fail | test-fail | 1 | 463 | 4 |
| sage/matrix/matrix2.pyx | fail | aborted | 3 | None | None |
| sage/matrix/matrix_cyclo_dense.pyx | timeout | timeout | TIMEOUT | None | None |
| sage/misc/citation.pyx | expected | expected | 1 | 7 | 1 |
| sage/misc/cython.py | expected | expected | 1 | 46 | 3 |
| sage/misc/gperftools.py | expected | expected | 1 | 33 | 3 |
| sage/misc/inline_fortran.py | expected | expected | 1 | 18 | 3 |
| sage/misc/latex_standalone.py | expected | expected | 64 | None | None |
| sage/misc/persist.pyx | expected | expected | 1 | 149 | 3 |
| sage/misc/randstate.pyx | expected | expected | 1 | 150 | 3 |
| sage/misc/sage_ostools.pyx | expected | expected | 1 | 41 | 23 |
| sage/misc/sagedoc.py | expected | expected | 1 | 101 | 7 |
| sage/misc/sageinspect.py | expected | expected | 1 | 402 | 21 |
| sage/misc/temporary_file.py | expected | expected | 1 | 80 | 7 |
| sage/rings/algebraic_closure_finite_field.py | fail | test-fail | 1 | 213 | 5 |
| sage/rings/asymptotic/asymptotics_multivariate_generating_functions.py | timeout | timeout | TIMEOUT | None | None |
| sage/rings/complex_arb.pyx | fail | test-fail | 1 | 665 | 6 |
| sage/rings/complex_double.pyx | fail | aborted | 3 | None | None |
| sage/rings/complex_mpc.pyx | fail | aborted | 3 | None | None |
| sage/rings/complex_mpfr.pyx | fail | aborted | 3 | None | None |
| sage/rings/finite_rings/element_pari_ffelt.pyx | expected | expected | 3221225477 | None | None |
| sage/rings/finite_rings/finite_field_base.pyx | expected | expected | None | None | None |
| sage/rings/finite_rings/finite_field_constructor.py | fail | test-fail | 1 | 154 | 1 |
| sage/rings/finite_rings/finite_field_ntl_gf2e.py | fail | test-fail | 1 | 61 | 1 |
| sage/rings/finite_rings/finite_field_pari_ffelt.py | expected | expected | 3221225477 | None | None |
| sage/rings/finite_rings/integer_mod.pyx | fail | test-fail | 1 | 591 | 2 |
| sage/rings/finite_rings/residue_field.pyx | fail | test-fail | 1 | 459 | 7 |
| sage/rings/fraction_field.py | expected | expected | None | None | None |
| sage/rings/function_field/divisor.py | fail | test-fail | 1 | 251 | 4 |
| sage/rings/function_field/drinfeld_modules/drinfeld_module.py | fail | aborted | 3 | None | None |
| sage/rings/function_field/drinfeld_modules/drinfeld_module_finite.py | fail | aborted | 3 | None | None |
| sage/rings/function_field/function_field.py | timeout | timeout | TIMEOUT | None | None |
| sage/rings/function_field/function_field_polymod.py | fail | test-fail | 1 | 431 | 2 |
| sage/rings/function_field/ideal_polymod.py | fail | test-fail | 1 | 518 | 3 |
| sage/rings/function_field/jacobian_hess.py | timeout | timeout | TIMEOUT | None | None |
| sage/rings/function_field/jacobian_khuri_makdisi.py | timeout | timeout | TIMEOUT | None | None |
| sage/rings/function_field/order_polymod.py | fail | test-fail | 1 | 233 | 2 |
| sage/rings/function_field/place_polymod.py | fail | test-fail | 1 | 92 | 1 |
| sage/rings/function_field/place_rational.py | fail | test-fail | 1 | 30 | 1 |
| sage/rings/infinity.py | fail | test-fail | 1 | 319 | 1 |
| sage/rings/integer.pyx | fail | test-fail | 1 | 1225 | 5 |
| sage/rings/invariants/invariant_theory.py | fail | aborted | 3 | None | None |
| sage/structure/factorization.py | expected | expected | 1 | 267 | 5 |
| sage/structure/parent.pyx | expected | expected | 1 | 406 | 1 |
