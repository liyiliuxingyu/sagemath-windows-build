# FFLAS-FFPACK / LinBox 原生移植进展报告

日期：2026-12-09。对应剩余问题调查中的 C 项：原生（MSVC ABI）构建
FFLAS-FFPACK/LinBox，以恢复 `matrix_rational_sparse`、
`matrix_modn_dense_double` 及 LinBox 相关算法
（`right_kernel(algorithm='linbox')` 等）。

## 关键发现
- 源码已在 `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\linalg-src`（fflas-ffpack-2.5.0、
  linbox-1.7.0、givaro-4.2.0）。
- **FFLAS-FFPACK 2.5.0 除 tests/examples/benchmarks 外是 header-only**，
  Sage 使用场景不需要编译库。
- **LinBox 1.7 除测试/基准外只需编译 5 个源文件**：
  `linbox/algorithms/diophantine-solver.C`、`linbox/dummy.C`、
  `linbox/randiter/mersenne-twister.C`、`linbox/util/debug.C`、
  `linbox/util/error.C`；其余均为头文件/内联模板。
- 补丁后 **clang-cl（MSVC ABI）可以编译两套头文件**；MSVC `cl` 不行
  （严格两阶段/模板实例化与 alternative token 问题）。

## 已完成（工作目录）
### FFLAS-FFPACK：`D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\fflas-msvc\include\fflas-ffpack`
补丁（可复现脚本：`D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\fflas_linbox_msvc_setup.py`）：
1. `config.h`：原生 Windows 配置（C++11、int128、小端；无 BLAS/LAPACK/
   pthreads）。
2. `config-blas.h`：完整参考版 CBLAS shim（float/double 的 copy/scal/
   axpy/dot/gemm/gemv/ger/syrk/trsm），无需 BLAS 库。
3. `utils/align-allocator.h`：MSVC 下用 `_aligned_malloc`/`_aligned_free`。
4. `paladin/parallel.h`：顺序宏改用 `...`/`__VA_ARGS__`，替换 GNU
   `Args...`；`RETURNPARAM` 修正。
5. `field/rns-double.inl`：宏参数内嵌 `#ifdef` 的 `PARFOR1D` 块改为普通循环。
6. Givaro 头：`recint/rmdefine.h` 增加 `MG_DEFAULT` 回退；
   `modular-implem.h` 包含 `givaro/givcategory.h`；Givaro shim 的 `pid_t`
   在 x64 统一为 `__int64`（与 winpthreads 一致）。
结果：`fflas_test1.cpp`（包含全部 FFLAS 头）用 **clang-cl 编译 0 错误**；
`cl` 仍在 Givaro `Modular<RNSIntegerMod>` 的提前模板实例化处失败。

### LinBox：`D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\linbox-msvc\include\linbox`
- 头文件已从 `linbox-1.7.0/linbox` 复制。
- `config.h` 重写为原生配置（C++11、int128、小端，启用 FLINT/MPFR/NTL，
  无 pthreads/IML/OCL/MPI；增加 `__LINBOX_SIZEOF_*`：long=4、
  size_t/void*=8 等）。
- 包含 `<linbox/matrix/{dense,sparse}-matrix.h>`、`solutions/{rank,solve,
  det}.h`、`algorithms/rational-solver.h` 的 smoke test 用
  **clang-cl `/std:c++14` 编译 0 错误**。
- `cl` 对同一头文件集失败（43 个错误：`and`/`or` alternative token、
  `polynomial-matrix.h` 偏特化问题等）。

## 下一步计划
1. 用 clang-cl（`/std:c++14`）把 5 个 LinBox `.C` 编译成 `liblinbox.lib`，
   链接一个小 rank/solve 测试验证库。
2. 决定 LinBox 相关扩展模块的集成方式（项目主编译器是 `cl`）：
   (a) 用 Cython + clang-cl 手工构建 `sage.libs.linbox` 绑定、
       `matrix_rational_sparse`、`matrix_modn_dense_double` 并安装 pyd
       （与 T77 原生 GAP 模块相同做法）；或
   (b) 把这些目标的构建切到 clang-cl（meson 改动更大）。
3. 重新启用两个矩阵模块（或安装手工 pyd），运行其 doctest：
   `matrix_rational_sparse.pyx`、`matrix_modn_dense_double.pyx`、
   `matrix2.pyx`（`right_kernel(algorithm='linbox')`）、
   `matrix0.pyx`（`_change_implementation`）。
4. 运行矩阵/LinBox 更大范围回归并更新基线/文档。

## 风险/说明
- MSVC `cl` 无法编译 LinBox 头文件集；相关模块必须用 clang-cl 构建
  （与其余 MSVC ABI 构建兼容）。
- Givaro shim `pid_t` 修改属于环境状态（已记录）。
- `matrix_integer_dense` 等仍使用 FLINT-only 回退；手工 LinBox 构建成功后可再评估。
