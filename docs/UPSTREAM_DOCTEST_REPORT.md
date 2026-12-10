# Upstream Sage 10.10 doctest report (native Windows)

Generated: 2026-12-10 16:06:35

Runner: per-file sage.doctest --serial, results reconstructed from
logs / JSONL journals; statuses: PASS, FAIL, TIMEOUT, CRASH, UNKNOWN.

## Summary

| status | count |
|---|---|
| CRASH? | 4 |
| FAIL | 86 |
| PASS | 2045 |
| TIMEOUT | 58 |
| UNKNOWN | 28 |
| **total classified** | **2221** |

## FAIL files (86)

- sage/algebras/askey_wilson.py
- sage/algebras/free_algebra.py
- sage/algebras/fusion_rings/fast_parallel_fusion_ring_braid_repn.pyx
- sage/algebras/fusion_rings/fusion_ring.py
- sage/algebras/fusion_rings/shm_managers.pyx
- sage/algebras/quantum_oscillator.py
- sage/algebras/quatalg/quaternion_algebra.py
- sage/algebras/quatalg/quaternion_algebra_element.pyx
- sage/algebras/quaternion_algebra_element.py
- sage/algebras/rational_cherednik_algebra.py
- sage/algebras/tensor_algebra.py
- sage/algebras/yangian.py
- sage/all.py
- sage/arith/long.pxd
- sage/calculus/calculus.py
- sage/calculus/ode.pyx
- sage/calculus/tests.py
- sage/calculus/transforms/dft.py
- sage/calculus/transforms/fft.pyx
- sage/calculus/var.pyx
- sage/calculus/wester.py
- sage/categories/action.pyx
- sage/categories/algebra_functor.py
- sage/categories/category_with_axiom.py
- sage/categories/classical_crystals.py
- sage/categories/coalgebras.py
- sage/categories/commutative_rings.py
- sage/categories/complex_reflection_or_generalized_coxeter_groups.py
- sage/categories/covariant_functorial_construction.py
- sage/categories/coxeter_groups.py
- sage/categories/discrete_valuation.py
- sage/categories/drinfeld_modules.py
- sage/categories/enumerated_sets.py
- sage/categories/examples/filtered_algebras_with_basis.py
- sage/categories/finite_dimensional_algebras_with_basis.py
- sage/categories/finite_dimensional_lie_algebras_with_basis.py
- sage/categories/finite_monoids.py
- sage/categories/finite_posets.py
- sage/categories/loop_crystals.py
- sage/categories/posets.py
- sage/categories/primer.py
- sage/categories/pushout.py
- sage/categories/quotient_fields.py
- sage/categories/vector_spaces.py
- sage/coding/abstract_code.py
- sage/coding/code_bounds.py
- sage/coding/linear_code.py
- sage/coding/subfield_subcode.py
- sage/coding/two_weight_db.py
- sage/combinat/alternating_sign_matrix.py
- sage/databases/db_modular_polynomials.py
- sage/geometry/polyhedron/backend_cdd_rdf.py
- sage/geometry/polyhedron/backend_number_field.py
- sage/geometry/polyhedron/base_RDF.py
- sage/geometry/polyhedron/base_mutable.py
- sage/graphs/graph_decompositions/tdlib.pyx
- sage/graphs/mcqd.pyx
- sage/interacts/library_cython.pyx
- sage/interfaces/gap_workspace.py
- sage/interfaces/jmoldata.py
- sage/interfaces/quit.py
- sage/libs/gap/saved_workspace.py
- sage/libs/homfly.pyx
- sage/matrix/misc_flint.pyx
- sage/misc/citation.pyx
- sage/misc/gperftools.py
- sage/misc/inline_fortran.py
- sage/misc/sage_ostools.pyx
- sage/modules/vector_callable_symbolic_dense.py
- sage/repl/configuration.py
- sage/repl/ipython_kernel/install.py
- sage/repl/ipython_kernel/kernel.py
- sage/repl/rich_output/buffer.py
- sage/repl/rich_output/pretty_print.py
- sage/rings/finite_rings/finite_field_ntl_gf2e.py
- sage/rings/finite_rings/finite_field_pari_ffelt.py
- sage/rings/function_field/extensions.py
- sage/rings/function_field/order.py
- sage/rings/number_field/small_primes_of_degree_one.py
- sage/schemes/elliptic_curves/jacobian.py
- sage/schemes/hyperelliptic_curves/jacobian_endomorphism_utils.py
- sage/schemes/plane_conics/con_finite_field.py
- sage/symbolic/constants_c_impl.pxi
- sage/symbolic/maxima_wrapper.py
- sage/symbolic/operators.py
- sage/symbolic/series_impl.pxi

## TIMEOUT files (58)

- sage/algebras/hecke_algebras/cubic_hecke_base_ring.py
- sage/algebras/hecke_algebras/cubic_hecke_matrix_rep.py
- sage/algebras/iwahori_hecke_algebra.py
- sage/algebras/jordan_algebra.py
- sage/algebras/letterplace/free_algebra_element_letterplace.pyx
- sage/algebras/letterplace/free_algebra_letterplace.pyx
- sage/algebras/letterplace/letterplace_ideal.pyx
- sage/algebras/lie_algebras/affine_lie_algebra.py
- sage/algebras/lie_algebras/bch.py
- sage/algebras/lie_algebras/bgg_dual_module.py
- sage/algebras/lie_algebras/center_uea.py
- sage/algebras/lie_algebras/classical_lie_algebra.py
- sage/algebras/lie_algebras/examples.py
- sage/algebras/lie_algebras/free_lie_algebra.py
- sage/algebras/lie_algebras/heisenberg.py
- sage/algebras/lie_algebras/lie_algebra.py
- sage/algebras/lie_algebras/lie_algebra_element.pyx
- sage/algebras/lie_algebras/morphism.py
- sage/algebras/lie_algebras/nilpotent_lie_algebra.py
- sage/algebras/lie_algebras/onsager.py
- sage/algebras/lie_algebras/poincare_birkhoff_witt.py
- sage/algebras/lie_algebras/quotient.py
- sage/algebras/lie_algebras/representation.py
- sage/algebras/lie_algebras/structure_coefficients.py
- sage/algebras/lie_algebras/subalgebra.py
- sage/algebras/lie_algebras/verma_module.py
- sage/algebras/lie_algebras/virasoro.py
- sage/algebras/quantum_groups/quantum_group_gap.py
- sage/algebras/quantum_groups/representations.py
- sage/algebras/schur_algebra.py
- sage/algebras/shuffle_algebra.py
- sage/algebras/splitting_algebra.py
- sage/algebras/steenrod/steenrod_algebra_bases.py
- sage/algebras/steenrod/steenrod_algebra_misc.py
- sage/algebras/steenrod/steenrod_algebra_mult.py
- sage/algebras/weyl_algebra.py
- sage/algebras/yokonuma_hecke_algebra.py
- sage/calculus/desolvers.py
- sage/calculus/functional.py
- sage/calculus/integration.pyx
- sage/calculus/riemann.pyx
- sage/categories/bialgebras_with_basis.py
- sage/categories/category.py
- sage/categories/category_types.py
- sage/categories/crystals.py
- sage/categories/fields.py
- sage/categories/filtered_modules_with_basis.py
- sage/categories/finite_complex_reflection_groups.py
- sage/categories/finite_coxeter_groups.py
- sage/categories/finite_dimensional_modules_with_basis.py
- sage/categories/finite_dimensional_semisimple_algebras_with_basis.py
- sage/categories/simplicial_sets.py
- sage/combinat/cluster_algebra_quiver/cluster_seed.py
- sage/combinat/cluster_algebra_quiver/quiver.py
- sage/combinat/cluster_algebra_quiver/quiver_mutation_type.py
- sage/combinat/colored_permutations.py
- sage/combinat/combinat.py
- sage/combinat/combinat_cython.pyx

## UNKNOWN files (28)

- sage/algebras/fusion_rings/f_matrix.py
- sage/algebras/hecke_algebras/cubic_hecke_algebra.py
- sage/arith/misc.py
- sage/categories/rngs.py
- sage/features/interfaces.py
- sage/groups/pari_group.py
- sage/libs/libecm.pyx
- sage/libs/linkages/padics/unram_shared.pxi
- sage/libs/ntl/error.pyx
- sage/libs/ntl/ntl_GF2EContext.pyx
- sage/libs/ntl/ntl_GF2EX.pyx
- sage/libs/ntl/ntl_ZZ_pContext.pyx
- sage/libs/ntl/ntl_ZZ_pEContext.pyx
- sage/libs/ntl/ntl_lzz_pContext.pyx
- sage/libs/pari/convert_sage_complex_double.pyx
- sage/manifolds/chart.py
- sage/modular/abvar/abvar_newform.py
- sage/modular/hecke/element.py
- sage/repl/ipython_tests.py
- sage/rings/finite_rings/maps_finite_field.py
- sage/rings/function_field/place_rational.py
- sage/rings/padics/eisenstein_extension_generic.py
- sage/rings/padics/misc.py
- sage/rings/padics/unramified_extension_generic.py
- sage/rings/polynomial/complex_roots.py
- sage/schemes/hyperelliptic_curves/hypellfrob.pyx
- sage/schemes/hyperelliptic_curves/jacobian_homset_inert.py
- sage/schemes/hyperelliptic_curves/jacobian_homset_ramified.py

