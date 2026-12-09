# Automated doctest baseline (resumable)

Generated: 2026-12-08 17:11:54

State: doctest_baseline_state.json; expected-failure list: doctest_baseline_expected.json

Summary: 282 runs, 235 ok, 17 expected, 30 failed.

## Expected failures (Windows/optional limitations)

| file | reason |
|---|---|
| sage/misc/citation.pyx | optional/feature-gated citation examples |
| sage/misc/cython.py | MSVC/editable environment assumptions in cython() doctests |
| sage/misc/gperftools.py | optional gperftools/libprofiler not available |
| sage/misc/inline_fortran.py | gfortran not available on native Windows |
| sage/misc/latex_standalone.py | external LaTeX conversion tool missing |
| sage/misc/persist.pyx | pickle cache/target path assumptions |
| sage/misc/randstate.pyx | subsage helper unavailable |
| sage/misc/sage_ostools.pyx | POSIX utilities (ls etc.); pure-Python fallback is used instead |
| sage/misc/sagedoc.py | documentation path/content differences |
| sage/misc/sageinspect.py | Windows absolute path differences |
| sage/misc/temporary_file.py | POSIX permission-bit doctests |
| sage/rings/finite_rings/element_pari_ffelt.pyx | LLP64/32-bit-limb limitation: large-characteristic polynomial rings needed by pari_ffelt (p > 2^32) unsupported (FLINT cparent 32-bit; NTL path crashes) |
| sage/rings/finite_rings/finite_field_base.pyx | large-characteristic (p > 2^32) finite-field constructions (LLP64/32-bit-limb limitation; NTL unavailable) |
| sage/rings/finite_rings/finite_field_pari_ffelt.py | LLP64/32-bit-limb limitation: large-characteristic polynomial rings needed by pari_ffelt (p > 2^32) unsupported (FLINT cparent 32-bit; NTL path crashes) |
| sage/rings/fraction_field.py | localization/coercion doctests abort in the native-Windows build (was a timeout in T84; residual) |
| sage/structure/factorization.py | pre-existing univariate ZZ content/unit normalization difference |
| sage/structure/parent.pyx | number-field list() ordering difference |

## Failures requiring triage

| file | status | rc | tests | failures |
|---|---|---|---|---|
| sage/matrix/args.pyx | fail | 1 | 191 | 1 |
| sage/matrix/constructor.pyx | fail | 1 | 155 | 1 |
| sage/matrix/matrix0.pyx | fail | 1 | 990 | 3 |
| sage/matrix/matrix1.pyx | fail | 1 | 463 | 4 |
| sage/matrix/matrix2.pyx | fail | 3 | None | None |
| sage/matrix/matrix_cyclo_dense.pyx | timeout | TIMEOUT | None | None |
| sage/rings/algebraic_closure_finite_field.py | fail | 1 | 213 | 5 |
| sage/rings/asymptotic/asymptotics_multivariate_generating_functions.py | timeout | TIMEOUT | None | None |
| sage/rings/complex_arb.pyx | fail | 1 | 665 | 6 |
| sage/rings/complex_double.pyx | fail | 3 | None | None |
| sage/rings/complex_mpc.pyx | fail | 3 | None | None |
| sage/rings/complex_mpfr.pyx | fail | 3 | None | None |
| sage/rings/finite_rings/finite_field_constructor.py | fail | 1 | 154 | 1 |
| sage/rings/finite_rings/finite_field_ntl_gf2e.py | fail | 1 | 61 | 1 |
| sage/rings/finite_rings/integer_mod.pyx | fail | 1 | 591 | 2 |
| sage/rings/finite_rings/residue_field.pyx | fail | 1 | 459 | 7 |
| sage/rings/function_field/divisor.py | fail | 1 | 251 | 4 |
| sage/rings/function_field/drinfeld_modules/drinfeld_module.py | fail | 3 | None | None |
| sage/rings/function_field/drinfeld_modules/drinfeld_module_finite.py | fail | 3 | None | None |
| sage/rings/function_field/function_field.py | timeout | TIMEOUT | None | None |
| sage/rings/function_field/function_field_polymod.py | fail | 1 | 431 | 2 |
| sage/rings/function_field/ideal_polymod.py | fail | 1 | 518 | 3 |
| sage/rings/function_field/jacobian_hess.py | timeout | TIMEOUT | None | None |
| sage/rings/function_field/jacobian_khuri_makdisi.py | timeout | TIMEOUT | None | None |
| sage/rings/function_field/order_polymod.py | fail | 1 | 233 | 2 |
| sage/rings/function_field/place_polymod.py | fail | 1 | 92 | 1 |
| sage/rings/function_field/place_rational.py | fail | 1 | 30 | 1 |
| sage/rings/infinity.py | fail | 1 | 319 | 1 |
| sage/rings/integer.pyx | fail | 1 | 1225 | 5 |
| sage/rings/invariants/invariant_theory.py | fail | 3 | None | None |

## All runs

| file | status | tests | failures | secs |
|---|---|---|---|---|
| sage/matrix/__init__.py | ok | 0 | None | 10.9 |
| sage/matrix/action.pyx | ok | 112 | None | 9.9 |
| sage/matrix/all.py | ok | 0 | None | 9.4 |
| sage/matrix/args.pyx | fail | 191 | 1 | 28.7 |
| sage/matrix/benchmark.py | ok | 0 | None | 9.5 |
| sage/matrix/berlekamp_massey.py | ok | 7 | None | 9.8 |
| sage/matrix/change_ring.pyx | ok | 4 | None | 9.6 |
| sage/matrix/compute_J_ideal.py | ok | 99 | None | 11.3 |
| sage/matrix/constructor.pyx | fail | 155 | 1 | 10.4 |
| sage/matrix/docs.py | ok | 55 | None | 9.5 |
| sage/matrix/echelon_matrix.pyx | ok | 12 | None | 16.0 |
| sage/matrix/matrix0.pyx | fail | 990 | 3 | 36.0 |
| sage/matrix/matrix1.pyx | fail | 463 | 4 | 31.8 |
| sage/matrix/matrix2.pyx | fail | None | None | 31.3 |
| sage/matrix/matrix_cdv.pyx | ok | 10 | None | 9.5 |
| sage/matrix/matrix_complex_ball_dense.pyx | ok | 143 | None | 27.0 |
| sage/matrix/matrix_complex_double_dense.pyx | ok | 13 | None | 26.9 |
| sage/matrix/matrix_cyclo_dense.pyx | timeout | None | None | 900.2 |
| sage/misc/__init__.py | ok | 0 | None | 26.0 |
| sage/misc/abstract_method.py | ok | 33 | None | 41.8 |
| sage/misc/all.py | ok | 0 | None | 9.5 |
| sage/misc/allocator.pyx | ok | 0 | None | 9.5 |
| sage/misc/banner.py | ok | 12 | None | 9.5 |
| sage/misc/benchmark.py | ok | 18 | None | 13.6 |
| sage/misc/binary_tree.pyx | ok | 61 | None | 10.4 |
| sage/misc/bindable_class.py | ok | 47 | 1 | 13.6 |
| sage/misc/c3.pyx | ok | 40 | None | 9.6 |
| sage/misc/c3_controlled.pyx | ok | 221 | None | 11.1 |
| sage/misc/cachefunc.pyx | ok | 856 | None | 48.1 |
| sage/misc/call.py | ok | 28 | None | 30.1 |
| sage/misc/callable_dict.pyx | ok | 12 | None | 9.5 |
| sage/misc/citation.pyx | expected | 7 | 1 | 26.9 |
| sage/misc/classcall_metaclass.pyx | ok | 78 | None | 9.5 |
| sage/misc/classgraph.py | ok | 8 | None | 9.7 |
| sage/misc/compat.py | ok | 1 | None | 9.4 |
| sage/misc/constant_function.pyx | ok | 21 | None | 9.4 |
| sage/misc/converting_dict.py | ok | 65 | None | 10.7 |
| sage/misc/copying.py | ok | 0 | None | 9.4 |
| sage/misc/cython.py | expected | 46 | 3 | 52.8 |
| sage/misc/decorators.py | ok | 132 | None | 27.0 |
| sage/misc/defaults.py | ok | 14 | None | 9.4 |
| sage/misc/derivative.pyx | ok | 29 | None | 26.9 |
| sage/misc/dev_tools.py | ok | 60 | None | 30.9 |
| sage/misc/edit_module.py | ok | 16 | 2 | 26.8 |
| sage/misc/element_with_label.py | ok | 50 | None | 28.0 |
| sage/misc/explain_pickle.py | ok | 350 | None | 27.8 |
| sage/misc/fast_methods.pyx | ok | 80 | None | 13.2 |
| sage/misc/flatten.py | ok | 15 | None | 11.3 |
| sage/misc/fpickle.pyx | ok | 13 | None | 45.7 |
| sage/misc/func_persist.py | ok | 0 | None | 78.5 |
| sage/misc/function_mangling.pyx | ok | 32 | None | 10.2 |
| sage/misc/functional.py | ok | 426 | None | 103.4 |
| sage/misc/gperftools.py | expected | 33 | 3 | 135.0 |
| sage/misc/html.py | ok | 67 | None | 128.2 |
| sage/misc/inherit_comparison.pyx | ok | 7 | None | 96.0 |
| sage/misc/inline_fortran.py | expected | 18 | 3 | 63.2 |
| sage/misc/instancedoc.pyx | ok | 67 | None | 128.7 |
| sage/misc/latex.py | ok | 261 | None | 137.7 |
| sage/misc/latex_macros.py | ok | 11 | None | 11.3 |
| sage/misc/latex_standalone.py | expected | None | None | 81.7 |
| sage/misc/lazy_attribute.pyx | ok | 100 | None | 27.4 |
| sage/misc/lazy_format.py | ok | 23 | None | 32.5 |
| sage/misc/lazy_import.pyx | ok | 296 | None | 60.3 |
| sage/misc/lazy_import_cache.py | ok | 8 | 1 | 56.5 |
| sage/misc/lazy_list.pyx | ok | 236 | None | 10.6 |
| sage/misc/lazy_string.pyx | ok | 137 | None | 10.2 |
| sage/misc/map_threaded.py | ok | 5 | None | 35.2 |
| sage/misc/mathml.py | ok | 0 | None | 10.2 |
| sage/misc/messaging.py | ok | 2 | None | 10.6 |
| sage/misc/method_decorator.py | ok | 13 | None | 10.9 |
| sage/misc/misc.py | ok | 156 | None | 28.7 |
| sage/misc/misc_c.pyx | ok | 122 | 1 | 11.1 |
| sage/misc/mrange.py | ok | 96 | None | 10.0 |
| sage/misc/multireplace.py | ok | 4 | None | 9.6 |
| sage/misc/namespace_package.py | ok | 7 | None | 9.4 |
| sage/misc/nested_class.pyx | ok | 72 | 1 | 18.5 |
| sage/misc/object_multiplexer.py | ok | 15 | None | 9.6 |
| sage/misc/package.py | ok | 13 | None | 9.5 |
| sage/misc/package_dir.py | ok | 8 | 3 | 26.9 |
| sage/misc/pager.py | ok | 0 | None | 9.5 |
| sage/misc/parser.pyx | ok | 186 | None | 27.3 |
| sage/misc/persist.pyx | expected | 149 | 3 | 45.1 |
| sage/misc/pickle_old.pyx | ok | 0 | None | 9.5 |
| sage/misc/prandom.py | ok | 74 | None | 27.5 |
| sage/misc/profiler.py | ok | 0 | None | 9.5 |
| sage/misc/proof.py | ok | 0 | None | 9.4 |
| sage/misc/python.py | ok | 7 | None | 9.4 |
| sage/misc/random_testing.py | ok | 18 | None | 9.5 |
| sage/misc/randstate.pyx | expected | 150 | 3 | 26.6 |
| sage/misc/remote_file.py | ok | 1 | None | 9.7 |
| sage/misc/repr.py | ok | 34 | None | 27.3 |
| sage/misc/reset.pyx | ok | 35 | None | 27.1 |
| sage/misc/rest_index_of_methods.py | ok | 27 | None | 10.1 |
| sage/misc/sage_eval.py | ok | 43 | None | 29.3 |
| sage/misc/sage_input.py | ok | 737 | None | 27.4 |
| sage/misc/sage_ostools.py | ok | 0 | None | 9.7 |
| sage/misc/sage_ostools.pyx | expected | 41 | 23 | 9.7 |
| sage/misc/sage_timeit.py | ok | 44 | None | 29.3 |
| sage/misc/sage_timeit_class.pyx | ok | 6 | None | 12.5 |
| sage/misc/sage_unittest.py | ok | 88 | None | 15.5 |
| sage/misc/sagedoc.py | expected | 101 | 7 | 251.7 |
| sage/misc/sagedoc_conf.py | ok | 0 | None | 99.4 |
| sage/misc/sageinspect.py | expected | 402 | 21 | 101.8 |
| sage/misc/search.pyx | ok | 4 | None | 41.8 |
| sage/misc/session.pyx | ok | 61 | None | 14.3 |
| sage/misc/sh.py | ok | 1 | None | 11.4 |
| sage/misc/sphinxify.py | ok | 9 | None | 59.0 |
| sage/misc/stopgap.pyx | ok | 11 | None | 66.4 |
| sage/misc/superseded.py | ok | 66 | None | 120.1 |
| sage/misc/table.py | ok | 77 | None | 86.4 |
| sage/misc/temporary_file.py | expected | 80 | 7 | 11.9 |
| sage/misc/test_class_pickling.py | ok | 14 | None | 9.7 |
| sage/misc/test_nested_class.py | ok | 18 | None | 9.8 |
| sage/misc/timing.py | ok | 35 | None | 14.0 |
| sage/misc/trace.py | ok | 4 | None | 9.8 |
| sage/misc/unknown.py | ok | 22 | None | 10.0 |
| sage/misc/verbose.py | ok | 22 | None | 10.1 |
| sage/misc/viewer.py | ok | 49 | None | 10.2 |
| sage/misc/weak_dict.pyx | ok | 271 | None | 10.4 |
| sage/rings/__init__.py | ok | 0 | None | 64.5 |
| sage/rings/abc.pyx | ok | 80 | None | 49.0 |
| sage/rings/algebraic_closure_finite_field.py | fail | 213 | 5 | 18.8 |
| sage/rings/all.py | ok | 0 | None | 24.7 |
| sage/rings/asymptotic/__init__.py | ok | 0 | None | 10.8 |
| sage/rings/asymptotic/all.py | ok | 0 | None | 10.9 |
| sage/rings/asymptotic/asymptotic_expansion_generators.py | ok | 148 | None | 82.9 |
| sage/rings/asymptotic/asymptotic_ring.py | ok | 707 | None | 116.4 |
| sage/rings/asymptotic/asymptotics_multivariate_generating_functions.py | timeout | None | None | 1045.4 |
| sage/rings/asymptotic/growth_group.py | ok | 948 | None | 389.3 |
| sage/rings/asymptotic/growth_group_cartesian.py | ok | 227 | None | 34.2 |
| sage/rings/asymptotic/misc.py | ok | 158 | None | 13.4 |
| sage/rings/asymptotic/term_monoid.py | ok | 1119 | None | 12.9 |
| sage/rings/bernmm.pyx | ok | 25 | None | 12.0 |
| sage/rings/bernoulli_mod_p.pyx | ok | None | None | 10.1 |
| sage/rings/big_oh.py | ok | 39 | None | 37.3 |
| sage/rings/cc.py | ok | 0 | None | 29.6 |
| sage/rings/cfinite_sequence.py | ok | 269 | None | 39.7 |
| sage/rings/cif.py | ok | 0 | None | 12.7 |
| sage/rings/commutative_algebra.py | ok | 0 | None | 11.5 |
| sage/rings/complex_arb.pyx | fail | 665 | 6 | 35.9 |
| sage/rings/complex_conversion.pyx | ok | 4 | None | 29.3 |
| sage/rings/complex_double.pyx | fail | None | None | 33.0 |
| sage/rings/complex_interval.pyx | ok | 273 | None | 37.8 |
| sage/rings/complex_interval_field.py | ok | 131 | None | 39.4 |
| sage/rings/complex_mpc.pyx | fail | None | None | 34.6 |
| sage/rings/complex_mpfr.pyx | fail | None | None | 45.2 |
| sage/rings/continued_fraction.py | ok | 434 | None | 72.2 |
| sage/rings/continued_fraction_gosper.py | ok | 37 | None | 32.0 |
| sage/rings/convert/__init__.py | ok | 0 | None | 11.1 |
| sage/rings/convert/all.py | ok | 0 | None | 11.2 |
| sage/rings/convert/mpfi.pyx | ok | 57 | None | 12.9 |
| sage/rings/derivation.py | ok | 449 | None | 13.5 |
| sage/rings/factorint.pyx | ok | 24 | None | 12.2 |
| sage/rings/factorint_flint.pyx | ok | 10 | None | 11.4 |
| sage/rings/factorint_pari.pyx | ok | 4 | 1 | 12.0 |
| sage/rings/fast_arith.pyx | ok | 39 | None | 10.5 |
| sage/rings/finite_rings/__init__.py | ok | 0 | None | 10.6 |
| sage/rings/finite_rings/all.py | ok | 0 | None | 10.6 |
| sage/rings/finite_rings/conway_polynomials.py | ok | 57 | None | 10.6 |
| sage/rings/finite_rings/element_base.pyx | ok | None | None | 11.4 |
| sage/rings/finite_rings/element_givaro.pyx | ok | 249 | 58 | 14.5 |
| sage/rings/finite_rings/element_ntl_gf2e.pyx | ok | 186 | None | 14.6 |
| sage/rings/finite_rings/element_pari_ffelt.pyx | expected | None | None | 11.7 |
| sage/rings/finite_rings/finite_field_base.pyx | expected | None | None | 10.2 |
| sage/rings/finite_rings/finite_field_constructor.py | fail | 154 | 1 | 10.1 |
| sage/rings/finite_rings/finite_field_givaro.py | ok | 122 | 45 | 12.2 |
| sage/rings/finite_rings/finite_field_ntl_gf2e.py | fail | 61 | 1 | 9.9 |
| sage/rings/finite_rings/finite_field_pari_ffelt.py | expected | None | None | 9.9 |
| sage/rings/finite_rings/finite_field_prime_modn.py | ok | 48 | None | 23.7 |
| sage/rings/finite_rings/galois_group.py | ok | 20 | None | 39.4 |
| sage/rings/finite_rings/hom_finite_field.pyx | ok | 201 | None | 10.0 |
| sage/rings/finite_rings/hom_finite_field_givaro.pyx | ok | 44 | 18 | 10.0 |
| sage/rings/finite_rings/hom_prime_finite_field.pyx | ok | 21 | None | 9.9 |
| sage/rings/finite_rings/homset.py | ok | 67 | None | 10.0 |
| sage/rings/finite_rings/integer_mod.pyx | fail | 591 | 2 | 30.3 |
| sage/rings/finite_rings/integer_mod_ring.py | ok | None | None | 13.0 |
| sage/rings/finite_rings/maps_finite_field.py | ok | 31 | None | 86.0 |
| sage/rings/finite_rings/residue_field.pyx | fail | 459 | 7 | 28.9 |
| sage/rings/finite_rings/residue_field_givaro.pyx | ok | 30 | 2 | 10.3 |
| sage/rings/finite_rings/residue_field_ntl_gf2e.pyx | ok | 31 | None | 10.1 |
| sage/rings/finite_rings/residue_field_pari_ffelt.pyx | ok | 34 | None | 9.8 |
| sage/rings/fraction_field.py | expected | None | None | 961.9 |
| sage/rings/fraction_field_FpT.pyx | ok | 375 | None | 12.5 |
| sage/rings/fraction_field_element.pyx | ok | None | None | 29.6 |
| sage/rings/function_field/__init__.py | ok | 0 | None | 90.8 |
| sage/rings/function_field/all.py | ok | 0 | None | 31.5 |
| sage/rings/function_field/constructor.py | ok | 42 | None | 24.3 |
| sage/rings/function_field/derivations.py | ok | 17 | None | 13.2 |
| sage/rings/function_field/derivations_polymod.py | ok | 161 | None | 14.0 |
| sage/rings/function_field/derivations_rational.py | ok | 19 | None | 11.5 |
| sage/rings/function_field/differential.py | ok | 228 | None | 14.2 |
| sage/rings/function_field/divisor.py | fail | 251 | 4 | 14.3 |
| sage/rings/function_field/drinfeld_modules/__init__.py | ok | 0 | None | 10.5 |
| sage/rings/function_field/drinfeld_modules/action.py | ok | 47 | None | 9.9 |
| sage/rings/function_field/drinfeld_modules/all.py | ok | 0 | None | 10.9 |
| sage/rings/function_field/drinfeld_modules/anderson_motive.py | ok | 236 | None | 10.5 |
| sage/rings/function_field/drinfeld_modules/carlitz_module.py | ok | 41 | None | 9.8 |
| sage/rings/function_field/drinfeld_modules/drinfeld_module.py | fail | None | None | 14.0 |
| sage/rings/function_field/drinfeld_modules/drinfeld_module_charzero.py | ok | 125 | None | 11.0 |
| sage/rings/function_field/drinfeld_modules/drinfeld_module_finite.py | fail | None | None | 9.6 |
| sage/rings/function_field/drinfeld_modules/homset.py | ok | 215 | None | 10.8 |
| sage/rings/function_field/drinfeld_modules/morphism.py | ok | 274 | None | 10.3 |
| sage/rings/function_field/element.pyx | ok | 273 | None | 11.2 |
| sage/rings/function_field/element_polymod.pyx | ok | 69 | None | 10.7 |
| sage/rings/function_field/element_rational.pyx | ok | 83 | None | 9.8 |
| sage/rings/function_field/extensions.py | ok | 46 | None | 10.6 |
| sage/rings/function_field/function_field.py | timeout | None | None | 358.0 |
| sage/rings/function_field/function_field_polymod.py | fail | 431 | 2 | 181.0 |
| sage/rings/function_field/function_field_rational.py | ok | 152 | None | 13.9 |
| sage/rings/function_field/function_field_test.py | ok | 0 | None | 12.2 |
| sage/rings/function_field/hermite_form_polynomial.pyx | ok | 21 | None | 9.5 |
| sage/rings/function_field/ideal.py | ok | 365 | None | 15.5 |
| sage/rings/function_field/ideal_polymod.py | fail | 518 | 3 | 34.3 |
| sage/rings/function_field/ideal_rational.py | ok | 150 | None | 10.0 |
| sage/rings/function_field/jacobian_base.py | ok | 234 | None | 23.3 |
| sage/rings/function_field/jacobian_hess.py | timeout | None | None | 367.7 |
| sage/rings/function_field/jacobian_khuri_makdisi.py | timeout | None | None | 389.2 |
| sage/rings/function_field/jacobian_unique_hess.py | ok | 73 | None | 147.6 |
| sage/rings/function_field/khuri_makdisi.pyx | ok | 226 | None | 19.1 |
| sage/rings/function_field/maps.py | ok | 222 | None | 14.5 |
| sage/rings/function_field/order.py | ok | 47 | None | 11.0 |
| sage/rings/function_field/order_basis.py | ok | 112 | None | 10.0 |
| sage/rings/function_field/order_polymod.py | fail | 233 | 2 | 12.3 |
| sage/rings/function_field/order_rational.py | ok | 118 | None | 10.1 |
| sage/rings/function_field/place.py | ok | 94 | None | 10.7 |
| sage/rings/function_field/place_polymod.py | fail | 92 | 1 | 15.1 |
| sage/rings/function_field/place_rational.py | fail | 30 | 1 | 10.5 |
| sage/rings/function_field/riemann_roch.pyx | ok | 7 | None | 10.1 |
| sage/rings/function_field/valuation.py | ok | 339 | None | 11.8 |
| sage/rings/function_field/valuation_ring.py | ok | 52 | None | 9.8 |
| sage/rings/generic.py | ok | 89 | None | 9.8 |
| sage/rings/homset.py | ok | 50 | None | 9.7 |
| sage/rings/ideal.py | ok | 378 | None | 10.8 |
| sage/rings/ideal_monoid.py | ok | 48 | None | 9.5 |
| sage/rings/imaginary_unit.py | ok | 0 | None | 9.3 |
| sage/rings/infinity.py | fail | 319 | 1 | 59.3 |
| sage/rings/integer.pyx | fail | 1225 | 5 | 56.7 |
| sage/rings/integer_ring.pyx | ok | 227 | None | 51.1 |
| sage/rings/invariants/__init__.py | ok | 0 | None | 30.4 |
| sage/rings/invariants/all.py | ok | 0 | None | 10.5 |
| sage/rings/invariants/invariant_theory.py | fail | None | None | 70.9 |
| sage/rings/invariants/reconstruction.py | ok | 59 | None | 17.4 |
| sage/rings/laurent_series_ring.py | ok | 198 | None | 36.1 |
| sage/structure/__init__.py | ok | 0 | None | 10.7 |
| sage/structure/all.py | ok | 0 | None | 11.1 |
| sage/structure/category_object.pyx | ok | 161 | None | 33.0 |
| sage/structure/coerce.pyx | ok | 363 | None | 29.8 |
| sage/structure/coerce_actions.pyx | ok | 158 | 3 | 28.2 |
| sage/structure/coerce_dict.pyx | ok | 297 | None | 11.5 |
| sage/structure/coerce_exceptions.py | ok | 0 | None | 9.5 |
| sage/structure/coerce_maps.pyx | ok | 111 | None | 53.7 |
| sage/structure/debug_options.pyx | ok | 5 | None | 223.3 |
| sage/structure/dynamic_class.py | ok | 83 | 2 | 25.3 |
| sage/structure/element.pyx | ok | 718 | None | 170.2 |
| sage/structure/element_wrapper.pyx | ok | 160 | None | 278.5 |
| sage/structure/factorization.py | expected | 267 | 5 | 140.4 |
| sage/structure/factorization_integer.py | ok | 9 | None | 10.7 |
| sage/structure/factory.pyx | ok | 139 | None | 32.1 |
| sage/structure/formal_sum.py | ok | 85 | None | 29.0 |
| sage/structure/gens_py.py | ok | 0 | None | 9.5 |
| sage/structure/global_options.py | ok | 160 | None | 9.7 |
| sage/structure/indexed_generators.py | ok | 148 | None | 10.0 |
| sage/structure/list_clone.pyx | ok | 380 | None | 9.8 |
| sage/structure/list_clone_demo.pyx | ok | 43 | None | 9.5 |
| sage/structure/list_clone_timings.py | ok | 18 | None | 9.4 |
| sage/structure/list_clone_timings_cy.pyx | ok | 12 | None | 9.5 |
| sage/structure/mutability.pyx | ok | 68 | None | 12.5 |
| sage/structure/nonexact.py | ok | 11 | None | 9.6 |
| sage/structure/parent.pyx | expected | 406 | 1 | 35.8 |
| sage/structure/parent_gens.pyx | ok | 12 | None | 9.7 |
| sage/structure/proof/__init__.py | ok | 0 | None | 9.4 |
| sage/structure/proof/all.py | ok | 31 | None | 9.4 |
| sage/structure/proof/proof.py | ok | 50 | None | 9.7 |
| sage/structure/richcmp.pyx | ok | 56 | None | 10.0 |
| sage/structure/sage_object.pyx | ok | 136 | 1 | 34.2 |
| sage/structure/sage_object_test.py | ok | 0 | None | 11.8 |
| sage/structure/sequence.py | ok | 194 | None | 27.5 |
| sage/structure/set_factories.py | ok | 225 | None | 9.6 |
| sage/structure/set_factories_example.py | ok | 81 | None | 9.6 |
| sage/structure/support_view.py | ok | 38 | None | 9.5 |
| sage/structure/test_factory.py | ok | 6 | None | 9.5 |
| sage/structure/unique_representation.py | ok | 263 | None | 10.2 |
