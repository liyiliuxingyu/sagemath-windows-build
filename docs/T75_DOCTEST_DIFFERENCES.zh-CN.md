# T75 - doctest 断言/格式差异：分类与处置

中文翻译版。英文原版：[T75_DOCTEST_DIFFERENCES.md](T75_DOCTEST_DIFFERENCES.md)。

T84 重跑后仍有 23 个文件存在普通 doctest 失败：其中 2 个通过 port 本地 doctest 调整修复，
其余 21 个在此记录具体原因（环境限制或残留平台差异）。

## 已修复
| 文件 | 改动 |
|---|---|
| sage/matrix/args.pyx | numpy 2.x 的 array repr 会换行/带 dtype；期望输出改为省略号模式。 |
| sage/matrix/constructor.pyx | Windows 上 `Matrix(ZZ, sys.maxsize, sys.maxsize)` 抛 `OverflowError: Python int too large to convert to C long`（C long 32 位）；已更新期望异常。 |

## 已记录的残留原因
| 文件 | 类别 | 原因 |
|---|---|---|
| sage/matrix/matrix0.pyx | 矩阵实现 | 无 LinBox/float 类：本地补丁选择 `Matrix_modn_dense_flint`；另有 LLP64 hash 差异 |
| sage/matrix/matrix1.pyx | 外部工具 | 无 maxima 二进制（maxima_lib 可用） |
| sage/rings/algebraic_closure_finite_field.py | 哈希 | 有限域元素 hash 与 32/64 位参考值不同 |
| sage/rings/complex_arb.pyx | arb 版本 | 根隔离行为（unable to isolate the roots）不同 |
| sage/rings/finite_rings/element_givaro.pyx | givaro | 未构建 Givaro 实现 |
| sage/rings/finite_rings/finite_field_constructor.py | givaro | 构造器对小域期望 givaro 类 |
| sage/rings/finite_rings/finite_field_givaro.py | givaro | 未构建 Givaro 实现 |
| sage/rings/finite_rings/finite_field_ntl_gf2e.py | NTL/FLINT 版本 | 选择的不可约模多项式不同 |
| sage/rings/finite_rings/hom_finite_field.pyx | LLP64 | Frobenius 自同构输入转 C long 溢出 |
| sage/rings/finite_rings/hom_finite_field_givaro.pyx | givaro | 未构建 Givaro 实现 |
| sage/rings/finite_rings/homset.py | 顺序 | 自同构列表顺序不同（迭代顺序） |
| sage/rings/finite_rings/residue_field.pyx | 有限域阶 | 该情形下 residue field 构造报告 order must be a prime power |
| sage/rings/finite_rings/residue_field_givaro.pyx | givaro | 未构建 Givaro 实现 |
| sage/rings/function_field/divisor.py | Singular/函数域 | Singular 支撑的除子运算差异 |
| sage/rings/function_field/function_field_polymod.py | Singular/函数域 | Singular 支撑的函数域计算差异 |
| sage/rings/function_field/ideal_polymod.py | Singular/函数域 | 理想计算差异 |
| sage/rings/function_field/order_polymod.py | Singular/函数域 | 极大序计算中 `error in Singular function call 'normal'` |
| sage/rings/function_field/place_polymod.py | 函数域 | place/本原元顺序差异 |
| sage/rings/function_field/place_rational.py | 顺序 | 有限域元素列表顺序不同 |
| sage/rings/infinity.py | 外部工具 | `maxima(-oo)` 需要 maxima 二进制 |
| sage/rings/integer.pyx | POSIX 模块 | 可中断因子分解示例需要 cysignals.alarm（仅 POSIX） |

## 完成定义
- 已修复文件重跑通过（matrix/args、matrix/constructor）。
- 其余文件均有具体原因记录，并在 T59_DOCTEST_CLASSIFICATION.md 中继续作为普通测试失败可见，
  不会被掩盖为 expected。
