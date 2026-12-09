# Unbuilt Cython modules classification (T10)

| # | module | reason (evidence from source imports) | declared in dir meson.build | action |
|---|---|---|---|---|
| 1 | sage/coding/codecan/autgroup_can_label.pyx | platform/variant | yes | T03（依赖置换群/GAP） |
| 2 | sage/coding/codecan/codecan.pyx | platform/variant | yes | T03（依赖置换群/GAP） |
| 3 | sage/combinat/enumeration_mod_permgroup.pyx | platform/variant | yes | T03（依赖置换群/GAP） |
| 4 | sage/combinat/root_system/reflection_group_c.pyx | platform/variant | yes | T03（依赖置换群/GAP） |
| 5 | sage/combinat/root_system/reflection_group_element.pyx | platform/variant | yes | T03（依赖置换群/GAP） |
| 6 | sage/geometry/palp_normal_form.pyx | palp | yes | T13（libpalp normal form，或记录不支持） |
| 7 | sage/graphs/graph_decompositions/rankwidth.pyx | POSIX, rankwidth | yes | T12d（rankwidth 移植） |
| 8 | sage/graphs/mcqd.pyx | mcqd | no | T12d（mcqd 移植） |
| 9 | sage/groups/libgap_wrapper.pyx | GAP | yes | T02/T03 构建（GAP 库移植） |
| 10 | sage/groups/matrix_gps/group_element_gap.pyx | GAP | yes | T02/T03 构建（GAP 库移植） |
| 11 | sage/groups/perm_gps/partn_ref2/refinement_generic.pyx | GAP, POSIX | yes | T02/T03 构建（GAP 库移植） |
| 12 | sage/groups/perm_gps/permgroup_element.pyx | GAP, POSIX | yes | T02/T03 构建（GAP 库移植） |
| 13 | sage/interfaces/process.pyx | POSIX | yes | T07 已加纯 Python 回退（process.py） |
| 14 | sage/interfaces/sagespawn.pyx | POSIX | yes | T08 加纯 Python 回退（sagespawn.py） |
| 15 | sage/libs/braiding.pyx | POSIX, libbraiding | yes | T12b（libbraiding 移植） |
| 16 | sage/libs/coxeter3/coxeter.pyx | coxeter3 | yes | T12a（coxeter3 移植） |
| 17 | sage/libs/ecl.pyx | ECL/Maxima, POSIX | yes | T05（ECL/Maxima 移植） |
| 18 | sage/libs/gap/element.pyx | GAP, POSIX | yes | T02 构建（GAP 库移植） |
| 19 | sage/libs/gap/libgap.pyx | GAP | yes | T02 构建（GAP 库移植） |
| 20 | sage/libs/gap/util.pyx | GAP, POSIX | yes | T02 构建（GAP 库移植） |
| 21 | sage/libs/homfly.pyx | libhomfly | yes | T12b（libhomfly 移植） |
| 22 | sage/libs/lcalc/lcalc_Lfunction.pyx | lcalc | yes | T12c（lcalc 移植） |
| 23 | sage/libs/libecm.pyx | libecm | yes | T12c（libecm 移植） |
| 24 | sage/libs/sirocco.pyx | sirocco | yes | T12d（sirocco 移植） |
| 25 | sage/matrix/matrix_cyclo_dense.pyx | linbox | yes | T11（标准矩阵模块补齐） |
| 26 | sage/matrix/matrix_gap.pyx | GAP | yes | T02/T03 构建（GAP 库移植） |
| 27 | sage/matrix/matrix_modn_dense_double.pyx | fflas, givaro, linbox | yes | T11（标准矩阵模块补齐） |
| 28 | sage/matrix/matrix_modn_dense_float.pyx | fflas, givaro, linbox | yes | T11（标准矩阵模块补齐） |
| 29 | sage/matrix/matrix_rational_sparse.pyx | POSIX, givaro, linbox | yes | T11（标准矩阵模块补齐） |
| 30 | sage/misc/sage_ostools.pyx | POSIX | yes | T06 已加纯 Python 回退（sage_ostools.py） |
| 31 | sage/rings/finite_rings/element_givaro.pyx | GAP, givaro | yes | T13（Givaro 移植）或回退 |
| 32 | sage/rings/finite_rings/hom_finite_field_givaro.pyx | givaro | yes | T13（Givaro 移植） |
| 33 | sage/rings/padics/padic_relaxed_element.pyx | platform/variant | yes | T11（标准模块补齐） |
| 34 | sage/rings/polynomial/pbori/pbori.pyx | POSIX, pbori | yes | T13（Givaro/pbori 移植） |
| 35 | sage/rings/polynomial/polynomial_zz_pex.pyx | givaro | yes | T11（标准模块补齐） |

Total: 35 unbuilt modules.
