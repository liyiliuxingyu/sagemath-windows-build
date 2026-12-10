# linbox / Givaro / FFLAS-FFPACK 移植评估（T63）

中文翻译版。英文原版：[LINBOX_PORT_ASSESSMENT.md](LINBOX_PORT_ASSESSMENT.md)。

## 目标
用 MSVC 移植 Givaro -> FFLAS-FFPACK -> LinBox，解锁 7 个缺失的 Cython 模块
（matrix_modn_dense_float/double、matrix_rational_sparse、element_givaro、
hom_finite_field_givaro、pbori、polynomial_zz_pex）及对应 features。

## 调查结果（轮 4）
- conda-forge 有 givaro / fflas-ffpack / linbox / brial，但**均无 win-64 构建**，
  无法直接解包复用。
- 已从 GitHub 下载源码（SSL 吊销检查问题用 --ssl-no-revoke 绕过）并解压到
  D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\linalg-src：givaro-4.2.0、fflas-ffpack-2.5.0、linbox-1.7.0。
- 三者均使用 **GNU autotools**（configure + Makefile.in），无 CMake/MSVC 工程；
  依赖 POSIX 编译器、unistd.h、fork、GNU make，且大量使用 C++ 模板。
- 依赖：GMP（已有）、NTL/FLINT（已有）、BLAS/LAPACK（conda 部分可用）。

## 评估
- 原理上可用现有 msvc_compat.h/posixshim 方案原生移植，但每个库都需要：替换
  configure 探测、手工编译 100+ C++ 模板文件、修复大量 POSIX/GNU 特性。估计
  工作量 **数周（L+）**，且有较高 ABI/模板风险。
- 没有短期可维护路径：conda-forge 上游不支持 Windows/MSVC，而项目约束禁止
  MinGW/MSYS2。

## 建议
1. 本轮不做完整栈移植，记录为已知限制。
2. 若后续需要，先做 **Givaro**（最小），再 FFLAS，最后 LinBox；每层单独建任务
   并配自己的 MSVC 兼容层。
3. 在此之前 matrix_* 变体继续用可用的 libsingular 实现；givaro/pbori/fmpz_pex
   模块保持不可用。
