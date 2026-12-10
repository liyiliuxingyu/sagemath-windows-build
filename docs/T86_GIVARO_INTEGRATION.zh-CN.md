# T86 - 把 Givaro 核心库接入 Sage

中文翻译版。英文原版：[T86_GIVARO_INTEGRATION.md](T86_GIVARO_INTEGRATION.md)。

T76 用 clang-cl/MSVC 原生构建的 Givaro 4.2.0 核心库（`D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc`）现已链接进 Sage 的 Cython 模块。

## 构建系统改动（port 本地补丁）
- `src/meson.build`：Windows 下 `givaro` 改为 `declare_dependency`，编译参数指向 staged 头文件
  （`D:/sn/winports/givaro-msvc/include`）、shim include 目录、Sage 版 MSVC prelude
  （`msvc_prelude_sage.h`）与 `-D__GIVARO_GMP_NO_CXX`；链接参数为
  `D:/sn/winports/givaro-msvc/givaro.lib`。
- `src/sage/rings/finite_rings/meson.build`：givaro 的 C++ 模块以 `cpp_std=c++17` 构建（与 T76 独立构建一致）。
- `D:/sn/winports/givaro-msvc/include/givaro/givintnumtheo.inl`：为 MSVC 两阶段名字查找，把三处未限定的
  成员调用（`areEqual`、`init`）加上 `this->`。
- `D:/sn/winports/givaro-msvc/shim/msvc_prelude_sage.h`：新 prelude，只 typedef `uint`（PARI 已提供兼容的 64 位
  `ulong`；独立 prelude 的 `ulong` typedef 与 parigen.h 冲突）。

## 结果
- `element_givaro.cp312-win_amd64.pyd` 与 `hom_finite_field_givaro.cp312-win_amd64.pyd` 构建并 import 成功。
- `GF(9, 'a', implementation='givaro')` 返回 `FiniteField_givaro_with_category`，模多项式 `x^2 + 2*x + 2`。
- doctest：**element_givaro.pyx、finite_field_givaro.py、hom_finite_field_givaro.pyx、residue_field_givaro.pyx 全部通过**
  （此前分别为 58/45/18/2 个失败）。
- finite_field_constructor.py：失败从 5 降到 1（剩余一个是无关的大特征 GF(next_prime(2^63)^6) LLP64 情形）。

## 剩余
- FFLAS-FFPACK 与 LinBox 仍未构建；矩阵实现继续用 FLINT fallback，`sage.libs.linbox` 仍 absent。
- Givaro 目前是以静态库链接进两个模块；共享/安装布局是后续打包工作。
