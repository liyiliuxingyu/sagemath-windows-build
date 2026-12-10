# Upstream Sage 10.10 doctest report (native Windows)

Generated: 2026-12-10 11:39:34

Runner: run_upstream_doctests.py - each file runs in its own process
with output redirected to a log file (no pipes); state is resumable.

## Summary

| status | count |
|---|---|
| CRASH | 9 |
| CRASH_0xC0000409 | 2 |
| ERROR | 48 |
| FAIL | 26 |
| PASS | 1596 |
| **total** | **1681** |

## FAIL files

- sage/algebras/askey_wilson.py (rc=1, 9.7s)
- sage/algebras/free_algebra.py (rc=1, 35.3s)
- sage/algebras/fusion_rings/fast_parallel_fusion_ring_braid_repn.pyx (rc=1, 9.7s)
- sage/algebras/fusion_rings/fusion_ring.py (rc=1, 16.9s)
- sage/algebras/fusion_rings/shm_managers.pyx (rc=1, 11.6s)
- sage/algebras/quaternion_algebra_element.py (rc=None, 0.0s)
- sage/arith/long.pxd (rc=1, 26.6s)
- sage/arith/misc.py (rc=3221226505, 27.0s)
- sage/calculus/tests.py (rc=None, 0.0s)
- sage/geometry/polyhedron/base_RDF.py (rc=None, 0.0s)
- sage/graphs/dot2tex_utils.py (rc=None, 0.0s)
- sage/graphs/graph_decompositions/tdlib.pyx (rc=None, 0.0s)
- sage/graphs/mcqd.pyx (rc=None, 0.0s)
- sage/interacts/library_cython.pyx (rc=None, 0.0s)
- sage/interfaces/gap_workspace.py (rc=None, 0.0s)
- sage/interfaces/quit.py (rc=None, 0.0s)
- sage/libs/gap/saved_workspace.py (rc=None, 0.0s)
- sage/libs/homfly.pyx (rc=None, 0.0s)
- sage/matrix/misc_flint.pyx (rc=None, 0.0s)
- sage/misc/citation.pyx (rc=None, 0.0s)
- sage/misc/inline_fortran.py (rc=None, 0.0s)
- sage/modules/vector_callable_symbolic_dense.py (rc=None, 0.0s)
- sage/repl/configuration.py (rc=None, 0.0s)
- sage/schemes/plane_conics/con_finite_field.py (rc=None, 0.0s)
- sage/symbolic/constants_c_impl.pxi (rc=None, 0.0s)
- sage/symbolic/maxima_wrapper.py (rc=None, 0.0s)

## CRASH files

- sage/algebras/cluster_algebra.py (CRASH_0xC0000409, rc=3221226505)
- sage/algebras/fusion_rings/f_matrix.py (CRASH_0xC0000409, rc=3221226505)
- sage/categories/rngs.py (CRASH, rc=3221225477)
- sage/groups/pari_group.py (CRASH, rc=3221225477)
- sage/libs/libecm.pyx (CRASH, rc=3221225477)
- sage/libs/ntl/error.pyx (CRASH, rc=3221226505)
- sage/libs/ntl/ntl_GF2EContext.pyx (CRASH, rc=3221225477)
- sage/libs/ntl/ntl_ZZ_pContext.pyx (CRASH, rc=3221225477)
- sage/libs/ntl/ntl_lzz_pContext.pyx (CRASH, rc=3221225477)
- sage/schemes/hyperelliptic_curves/jacobian_homset_inert.py (CRASH, rc=3221225477)
- sage/schemes/hyperelliptic_curves/jacobian_homset_ramified.py (CRASH, rc=3221225477)

