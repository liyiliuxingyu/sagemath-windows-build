# T92 - 原生 FFLAS-FFPACK / LinBox 模块（已完成）

日期：2026-12-09。完成剩余问题调查中 C 项启动的 FFLAS/LinBox 原生移植。

## 已构建内容
### FFLAS-FFPACK 2.5.0（header-only）
- 从 `linalg-src/fflas-ffpack-2.5.0` 复制并打补丁到
  `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\fflas-msvc\include\fflas-ffpack`：原生 `config.h`、
  `config-blas.h` 中完整的参考 CBLAS shim（无需 BLAS 库）、
  `paladin/parallel.h` 的 MSVC 兼容宏、`utils/align-allocator.h` 用
  `_aligned_malloc`、`field/rns-double.inl` 的 GNU 变参 `PARFOR1D` 块
  改为普通循环。

### LinBox 1.7.0（头文件 + 5 个源文件）
- 从 `linalg-src/linbox-1.7.0/linbox` 复制到
  `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\linbox-msvc\include\linbox`；原生 `config.h` 含
  `__LINBOX_SIZEOF_*`，启用 FLINT/MPFR/NTL，无 POSIX/pthread/IML/OCL。
- 用 clang-cl 从 5 个库源文件构建 `liblinbox.lib`
  （`linbox/util/error.C`、`linbox/util/debug.C`、`linbox/dummy.C`、
  `linbox/randiter/mersenne-twister.C`、
  `linbox/algorithms/diophantine-solver.C`）。
- Givaro/shim 调整：`recint/rmdefine.h` 的 `MG_DEFAULT` 回退、
  `modular-implem.h` 包含 `givaro/givcategory.h`、Givaro shim 的 `pid_t`
  在 x64 统一为 `__int64`；新增 `omp.h` 桩；为 clang-cl 提供 `_udiv128`
  intrinsic shim（FLINT 头文件使用）。

### Sage 模块（Cython + clang-cl 手工构建）
由于 meson 项目编译器 `cl` 无法编译 LinBox 头文件，三个依赖 LinBox 的
扩展模块用 clang-cl（MSVC ABI）手工构建，并注册到 meson-python
editable install plan：
- `sage.matrix.matrix_modn_dense_float`
- `sage.matrix.matrix_modn_dense_double`
- `sage.matrix.matrix_rational_sparse`

可复现脚本：
- `build_linbox_native.bat`（头文件 -> liblinbox -> Cython -> clang-cl ->
  复制 pyd 到 `build/cp312/src/sage/matrix`）
- `patch_install_plan_linbox.py`（注册到
  `build/cp312/meson-info/intro-install_plan.json`；meson reconfigure
  后需重跑）
- `fflas_linbox_msvc_setup.py`（头文件 stage/适配）
- `run_verify.bat` 已自动重跑 install-plan 注册

## Sage 侧修改
- `src/sage/matrix/matrix_space.py`：
  - 恢复上游 `implementation.startswith('linbox')` 分支（`linbox`、
    `linbox-float`、`linbox-double`）；
  - 恢复上游 `Z/N` 矩阵默认实现选择（小尺寸 FLINT、较大尺寸 LinBox
    float/double）。
- 其他移植回退保持不变（不涉及 LinBox 的部分）。

## 验证
- `matrix_modn_dense_float.pyx`：**35 项 doctest 全部通过**。
- `matrix_modn_dense_double.pyx`：**41 项全部通过**。
- `matrix_rational_sparse.pyx`：**102 项全部通过**。
- `matrix_space.py`：475 项、**剩余 3 个失败**——全部来自既有移植限制
  （m4rie 支撑的 `Matrix_gf2e_dense` 被 `SAGE_ENABLE_GF2E_DENSE` 补丁默认
  关闭）；LinBox 相关期望现已通过（modn float/double 默认及显式
  `implementation='linbox'`）。
- `matrix0.pyx`：990 项、剩余 2 个失败（`__hash__` 值差异，既有环境/版本
  差异）；`_change_implementation` 期望现已通过。
- 完整 CI：**PASS**（doctor / verify_quick / check_final 93.4 秒）。
- `sage.all` 与矩阵运算验证通过；`MatrixSpace(QQ, sparse=True)` 现在返回
  `Matrix_rational_sparse`（det/rank 正确）。

## 仍存在的已知限制（既有，非 LinBox）
- m4rie 支撑的 `Matrix_gf2e_dense` 仍为可选
  （`SAGE_ENABLE_GF2E_DENSE=1`），因原生 m4rie 会崩溃；因此
  `matrix_space.py` 有 3 个 gf2e 相关失败。
- 矩阵 `__hash__` doctest 差异（环境/版本）。
- Windows 上 `cysignals.alarm` 缺失（中断性 doctest）。
