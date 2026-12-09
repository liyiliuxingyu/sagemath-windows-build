# 原生 Windows Sage 10.10 移植剩余问题调查

日期：2026-12-09。T91（GAP 修复）之后的后续排查：重跑 doctest 基线、
GAP 接口与可选能力矩阵，列出仍需处理的问题。

## 本次排查中已修复

### F1. LLP64（Windows 64 位）下多模 CRT 截断
- **现象**：`Matrix_cyclo_dense.charpoly()` 在分圆域上返回乱码系数
  （如 `(1257966803*zeta4 + 1257966804)*x^2 + ...` 而非 `x^2 + 1`），
  导致 `Matrix.is_diagonalizable()` 返回 `False`、`matrix2.pyx` doctest 中止。
- **根因**：`sage/arith/multi_modular.pyx` 用 `mpz_set_si` /
  `mpz_init_set_si` 把 `mod_int`（64 位，见 `sage/ext/mod_int.h`）转成 GMP
  值，而这两个函数的 C `long` 参数在 Windows 上只有 32 位；
  多模算法使用的素数接近 `MAX_MODULUS = 3037000498`（> 2^31），
  被符号截断后 CRT 乘积损坏。
- **修复**：新增内联辅助 `_mpz_set_mod_int`（用 `mpz_import` 按完整 8 字节
  导入），替换 `multi_modular.pyx` 中全部 6 处转换。
- **验证**：`MultiModularBasis([3037000493]).prod()` 现在等于
  `3037000493`；`matrix(CyclotomicField(4), [[0,1],[-1,0]]).charpoly()` 为
  `x^2 + 1`、`is_diagonalizable()` 为 `True`；
  `sage -t src/sage/arith/multi_modular.pyx` 通过（134 项）。

### F2. GAP 接口（T91 后续）
- `sage -t src/sage/interfaces/gap.py` 现在 **198 项全部通过**
  （此前 T33/T35 时代有 9 个失败）。

## 仍存在的问题（按类别）

### A. 平台限制：`cysignals.alarm` 不可用
- 本 Windows 构建中 `import cysignals.alarm` 失败（安装的 cysignals 不含该
  模块，其实现依赖 POSIX `alarm`）。
- `sage.doctest.util.ensure_interruptible_after` 会导入它，因此约 30 个
  doctest 文件在“可中断性”测试处失败（如 `matrix2.pyx:3464`）。
- 方案：①用 Windows 定时器 + cysignals 中断机制移植 `cysignals.alarm`；
  ②把这些 doctest 标记为 `# not tested`（记录为平台限制）；③继续记入基线。

### B. 缺少原生 C++ 矩阵模块（无 FFLAS/LinBox）
- `sage.matrix.matrix_rational_sparse` 与
  `sage.matrix.matrix_modn_dense_double` 缺失（其 meson 目标依赖
  FFLAS-FFPACK / LinBox，本移植未构建）。
- 影响：`Matrix.right_kernel_matrix(algorithm='linbox')` 与
  `Matrix._change_implementation` doctest 失败（AttributeError / 类不匹配）。
- 方案：构建 FFLAS-FFPACK + LinBox（工作量大），或标记相关 doctest 不支持。

### C. 环境/版本差异（小型 doctest 不匹配）
- `matrix0.pyx`：哈希值 doctest（`hash(m) in [hash32, hash64]`）与
  `_change_implementation`（期望缺失的 double 精度类）。
- `matrix2.pyx`：`right_kernel(algorithm='padic')` 返回同一基但符号相反
  （LLL 实现差异）。
- `complex_arb.pyx`：任意精度求根返回根而 doctest 期望报错（Arb 版本行为）。
- `finite_field_ntl_gf2e.py`：`modulus()` 返回另一个（合法）本原多项式
  （NTL/FLINT 实现选择）。
- `integer.pyx`：异常链格式不同（Python 3.12 / cypari2 traceback 文本）。
- 函数域文件（`divisor.py`、`function_field_polymod.py`、
  `ideal_polymod.py`、`order_polymod.py`、`place_*.py`）：place 排序/归一化
  与 PARI/FLINT 版本差异。
- 方案：更新对应 doctest 期望（记录为版本差异），或固定相关依赖版本。

### D. LLP64 / 大特征限制（已记录）
- `p > 2^32` 的 `GF(p^n)`、`element_pari_ffelt`、`finite_field_base`、
  `polynomial_zmod_flint` 超过 FLINT 32 位模数上限、以及相关 NTL 路径仍不
  支持（原生构建没有 64 位 NTL 包装）。属于已文档化限制（LIMITATIONS.md）。

### E. 本机超时的重型 doctest 文件
- `matrix_cyclo_dense.pyx`、`asymptotics_multivariate_generating_functions.py`、
  `function_field.py`、`jacobian_hess.py`、`jacobian_khuri_makdisi.py`
  在 4GB 测试机上超过 900 秒；不是缺陷，只是运行时间。

### F. 可选依赖/能力缺失（25 项）
- 按设计不可用的外部后端：`magma`、`maple`、`mathematica`、`matlab`、
  `macaulay2`、`octave`、`scilab`、`fricas`、`giac`、`regina`、`khoca`、
  `csdp`、`flatter`、`brial`、`cplex`、`gurobi`、`rpy2`、`ptyprocess`、
  `jupymake`、`rankwidth`、`sage_numerical_backends_coin`、
  `sage.libs.giac`、`32_bit`、`gap_package_atlasrep`、`gap_package_hap`。
- `atlasrep` 因 `orb` 内核模块无法在 MSVC GAP kernel 下加载而受阻；
  `hap` 在此 GAP 树中不可用。纯 GAP 包（含 Gauss）经修复后的 libgap 接口可用。

## 建议的后续步骤（按优先级）
1. 决定 `cysignals.alarm` 处置：移植它，或把约 30 个中断性 doctest 标记为
   已文档化的 Windows 限制（成本最低，可消除大量失败）。
2. 更新纯排序/符号/格式差异的 doctest 期望（函数域、padic kernel、NTL 模数、
   Python 3.12 traceback），记录为版本差异。
3. 评估原生构建 FFLAS-FFPACK + LinBox，以恢复 `matrix_rational_sparse` /
   `matrix_modn_dense_double`（工作量最大）。
4. 大特征与 GAP 编译模块限制维持文档化（本移植不再处理）。
