# T75 - doctest assertion/format differences: triage and disposition

English original. Chinese translation: [T75_DOCTEST_DIFFERENCES.zh-CN.md](T75_DOCTEST_DIFFERENCES.zh-CN.md).

Of the 23 files with ordinary doctest failures after the T84 rerun, 2 were fixed
by port-local doctest adjustments; the remaining 21 are recorded here with
concrete causes (environment limits or residual platform differences).

## Fixed
| file | change |
|---|---|
| sage/matrix/args.pyx | numpy 2.x array repr wraps lines / includes dtype; expected output now uses an ellipsis pattern. |
| sage/matrix/constructor.pyx | `Matrix(ZZ, sys.maxsize, sys.maxsize)` raises `OverflowError: Python int too large to convert to C long` on Windows (C long is 32-bit); expected exception updated. |

## Recorded residual causes
| file | category | cause |
|---|---|---|
| sage/matrix/matrix0.pyx | matrix impl | no LinBox/float class: local patch selects `Matrix_modn_dense_flint`; also LLP64 hash differences |
| sage/matrix/matrix1.pyx | external tool | `maxima` binary unavailable (maxima_lib works) |
| sage/rings/algebraic_closure_finite_field.py | hashing | finite-field element hash differs from the 32/64-bit reference hashes |
| sage/rings/complex_arb.pyx | arb version | root isolation behaviour (`unable to isolate the roots`) differs |
| sage/rings/finite_rings/element_givaro.pyx | givaro | Givaro implementation not built |
| sage/rings/finite_rings/finite_field_constructor.py | givaro | constructor expects givaro classes for small fields |
| sage/rings/finite_rings/finite_field_givaro.py | givaro | Givaro implementation not built |
| sage/rings/finite_rings/finite_field_ntl_gf2e.py | NTL/FLINT version | different irreducible modulus polynomial selected |
| sage/rings/finite_rings/hom_finite_field.pyx | LLP64 | exponent conversion to C long overflows for Frobenius endomorphism input |
| sage/rings/finite_rings/hom_finite_field_givaro.pyx | givaro | Givaro implementation not built |
| sage/rings/finite_rings/homset.py | ordering | endomorphism list order differs (iteration order) |
| sage/rings/finite_rings/residue_field.pyx | finite-field order | residue field construction reports 'order must be a prime power' for this case |
| sage/rings/finite_rings/residue_field_givaro.pyx | givaro | Givaro implementation not built |
| sage/rings/function_field/divisor.py | singular/function field | divisor arithmetic differences in Singular-backed code |
| sage/rings/function_field/function_field_polymod.py | singular/function field | differences in Singular-backed function-field computations |
| sage/rings/function_field/ideal_polymod.py | singular/function field | ideal computations differ |
| sage/rings/function_field/order_polymod.py | singular/function field | `error in Singular function call 'normal'` in maximal order computation |
| sage/rings/function_field/place_polymod.py | function field | place/primitive-element ordering differences |
| sage/rings/function_field/place_rational.py | ordering | finite-field element list order differs |
| sage/rings/infinity.py | external tool | `maxima(-oo)` needs the maxima binary |
| sage/rings/integer.pyx | POSIX module | interruptible factor examples need `cysignals.alarm` (POSIX-only) |

## Definition of done
- Fixed files re-run and passing (matrix/args, matrix/constructor).
- All other files have a concrete cause recorded here and remain visible as
  ordinary test failures in T59_DOCTEST_CLASSIFICATION.md; they are not
  masked as expected failures.
