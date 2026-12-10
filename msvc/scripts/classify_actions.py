"""Append an action column to the unbuilt module classification (T10)."""
import re
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\unbuilt_modules_classified.md"
t = open(p, encoding="utf-8").read()

actions = {
    "sage/libs/gap/element.pyx": "T02 构建（GAP 库移植）",
    "sage/libs/gap/libgap.pyx": "T02 构建（GAP 库移植）",
    "sage/libs/gap/util.pyx": "T02 构建（GAP 库移植）",
    "sage/groups/libgap_wrapper.pyx": "T02/T03 构建（GAP 库移植）",
    "sage/groups/matrix_gps/group_element_gap.pyx": "T02/T03 构建（GAP 库移植）",
    "sage/groups/perm_gps/permgroup_element.pyx": "T02/T03 构建（GAP 库移植）",
    "sage/groups/perm_gps/partn_ref2/refinement_generic.pyx": "T02/T03 构建（GAP 库移植）",
    "sage/matrix/matrix_gap.pyx": "T02/T03 构建（GAP 库移植）",
    "sage/coding/codecan/autgroup_can_label.pyx": "T03（依赖置换群/GAP）",
    "sage/coding/codecan/codecan.pyx": "T03（依赖置换群/GAP）",
    "sage/combinat/enumeration_mod_permgroup.pyx": "T03（依赖置换群/GAP）",
    "sage/combinat/root_system/reflection_group_c.pyx": "T03（依赖置换群/GAP）",
    "sage/combinat/root_system/reflection_group_element.pyx": "T03（依赖置换群/GAP）",
    "sage/rings/finite_rings/element_givaro.pyx": "T13（Givaro 移植）或回退",
    "sage/libs/ecl.pyx": "T05（ECL/Maxima 移植）",
    "sage/interfaces/process.pyx": "T07 已加纯 Python 回退（process.py）",
    "sage/interfaces/sagespawn.pyx": "T08 加纯 Python 回退（sagespawn.py）",
    "sage/misc/sage_ostools.pyx": "T06 已加纯 Python 回退（sage_ostools.py）",
    "sage/libs/coxeter3/coxeter.pyx": "T12a（coxeter3 移植）",
    "sage/libs/braiding.pyx": "T12b（libbraiding 移植）",
    "sage/libs/homfly.pyx": "T12b（libhomfly 移植）",
    "sage/libs/lcalc/lcalc_Lfunction.pyx": "T12c（lcalc 移植）",
    "sage/libs/libecm.pyx": "T12c（libecm 移植）",
    "sage/libs/sirocco.pyx": "T12d（sirocco 移植）",
    "sage/graphs/mcqd.pyx": "T12d（mcqd 移植）",
    "sage/graphs/graph_decompositions/rankwidth.pyx": "T12d（rankwidth 移植）",
    "sage/matrix/matrix_cyclo_dense.pyx": "T11（标准矩阵模块补齐）",
    "sage/matrix/matrix_modn_dense_double.pyx": "T11（标准矩阵模块补齐）",
    "sage/matrix/matrix_modn_dense_float.pyx": "T11（标准矩阵模块补齐）",
    "sage/matrix/matrix_rational_sparse.pyx": "T11（标准矩阵模块补齐）",
    "sage/rings/padics/padic_relaxed_element.pyx": "T11（标准模块补齐）",
    "sage/rings/polynomial/polynomial_zz_pex.pyx": "T11（标准模块补齐）",
    "sage/rings/finite_rings/hom_finite_field_givaro.pyx": "T13（Givaro 移植）",
    "sage/rings/polynomial/pbori/pbori.pyx": "T13（Givaro/pbori 移植）",
    "sage/geometry/palp_normal_form.pyx": "T13（libpalp normal form，或记录不支持）",
}

# add a column to the table: find header line and separator
lines = t.splitlines()
out = []
for line in lines:
    out.append(line)
    if line.startswith("| # | module |"):
        out[-1] = "| # | module | reason (evidence from source imports) | declared in dir meson.build | action |"
    elif line.startswith("|---|---|---|---|"):
        out[-1] = "|---|---|---|---|---|"
    elif line.startswith("| ") and line.count("|") >= 5 and "module" not in line:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 4:
            mod = cells[1]
            action = actions.get(mod, "T10 复核：根据依赖决定补构建/回退/不支持")
            out[-1] = "| " + cells[0] + " | " + mod + " | " + cells[2] + " | " + cells[3] + " | " + action + " |"
t = "\n".join(out) + "\n"
open(p, "w", encoding="utf-8", newline="\n").write(t)
print("updated", p)
