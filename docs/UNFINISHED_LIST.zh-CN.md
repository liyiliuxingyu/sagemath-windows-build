# 未修完工作清单（原生 Windows Sage 10.10 移植）

中文翻译版。英文原版：[UNFINISHED_LIST.md](UNFINISHED_LIST.md)。

生成时间：2026-12-08 09:29:00（任务板 72/72 已全部完成；本清单列出被有意保留、已记录而非隐藏的残留工作。）

## P0 - 崩溃/挂起（影响最大，正确性优先）

### 1. 栈溢出崩溃（0xC0000409）：19 个文件

- sage/rings/bernoulli_mod_p.pyx
- sage/rings/fraction_field_element.pyx
- sage/rings/function_field/derivations_polymod.py
- sage/rings/function_field/differential.py
- sage/rings/function_field/divisor.py
- sage/rings/function_field/function_field.py
- sage/rings/function_field/function_field_polymod.py
- sage/rings/function_field/function_field_rational.py
- sage/rings/function_field/ideal.py
- sage/rings/function_field/ideal_polymod.py
- sage/rings/function_field/jacobian_base.py
- sage/rings/function_field/jacobian_hess.py
- sage/rings/function_field/jacobian_khuri_makdisi.py
- sage/rings/function_field/jacobian_unique_hess.py
- sage/rings/function_field/khuri_makdisi.pyx
- sage/rings/function_field/maps.py
- sage/rings/function_field/place.py
- sage/rings/function_field/place_polymod.py
- sage/rings/function_field/riemann_roch.pyx

症状：doctest 进程以 STATUS_STACK_BUFFER_OVERRUN 退出，集中在函数域与 drinfeld 模块；疑似这些代码路径的深度递归（或栈空间不足），需要先用调试器/加大栈逐个定位。

### 2. 访问冲突（0xC0000005）：13 个文件

- sage/matrix/echelon_matrix.pyx
- sage/rings/finite_rings/element_base.pyx
- sage/rings/finite_rings/element_pari_ffelt.pyx
- sage/rings/finite_rings/finite_field_base.pyx
- sage/rings/finite_rings/finite_field_pari_ffelt.py
- sage/rings/finite_rings/integer_mod_ring.py
- sage/rings/function_field/drinfeld_modules/action.py
- sage/rings/function_field/drinfeld_modules/anderson_motive.py
- sage/rings/function_field/drinfeld_modules/carlitz_module.py
- sage/rings/function_field/drinfeld_modules/homset.py
- sage/rings/function_field/drinfeld_modules/morphism.py
- sage/rings/function_field/element.pyx
- sage/rings/function_field/extensions.py

集中在 PARI 支持的有限域模块与少量 drinfeld 模块；疑似 PARI 包装层的 ABI/生命周期问题或缺少空指针检查。

### 3. 异常中止（rc=3，无完整汇总）：7 个文件

- sage/matrix/matrix2.pyx
- sage/rings/complex_double.pyx
- sage/rings/complex_mpc.pyx
- sage/rings/complex_mpfr.pyx
- sage/rings/function_field/drinfeld_modules/drinfeld_module.py
- sage/rings/function_field/drinfeld_modules/drinfeld_module_finite.py
- sage/rings/invariants/invariant_theory.py

进程在打印 doctest 汇总前退出；complex_double/mpc/mpfr 为数值后端，其余为矩阵/drinfeld/invariant 测试。

### 4. 900 秒超时：4 个文件

- sage/matrix/matrix_cyclo_dense.pyx
- sage/rings/asymptotic/asymptotics_multivariate_generating_functions.py
- sage/rings/finite_rings/integer_mod.pyx
- sage/rings/fraction_field.py

本机上重型符号计算超过每文件 900 秒预算；加大超时或优化后可能通过。

## P1 - doctest 断言失败（数值/格式差异）：21 个文件

- sage/matrix/args.pyx
- sage/matrix/constructor.pyx
- sage/matrix/matrix0.pyx
- sage/matrix/matrix1.pyx
- sage/rings/algebraic_closure_finite_field.py
- sage/rings/complex_arb.pyx
- sage/rings/factorint_pari.pyx
- sage/rings/finite_rings/element_givaro.pyx
- sage/rings/finite_rings/finite_field_constructor.py
- sage/rings/finite_rings/finite_field_givaro.py
- sage/rings/finite_rings/finite_field_ntl_gf2e.py
- sage/rings/finite_rings/hom_finite_field.pyx
- sage/rings/finite_rings/hom_finite_field_givaro.pyx
- sage/rings/finite_rings/homset.py
- sage/rings/finite_rings/residue_field.pyx
- sage/rings/finite_rings/residue_field_givaro.pyx
- sage/rings/function_field/derivations.py
- sage/rings/function_field/order_polymod.py
- sage/rings/function_field/place_rational.py
- sage/rings/infinity.py
- sage/rings/integer.pyx

差异较小（PARI 精度、hash 值、有限域阶检查、unit/content 归一化）；其中 givaro 相关项在构建 givaro 后会消失。

## P2 - 缺失的可选 feature/库：33 项

### 线性代数（本轮评估为不可行，见 LINBOX_PORT_ASSESSMENT.zh-CN.md）：sage.libs.linbox

### GAP 编译型包（动态加载基础设施已完成，但官方 .so 为 Cygwin 构建无法加载）：gap_package_atlasrep、gap_package_hap

### 数值/MIP 后端：cplex、gurobi、sage_numerical_backends_coin、csdp

### 可选数学库/工具：brial、flatter、giac、sage.libs.giac、fricas、regina、kenzo、khoca、jupymake、plantri、buckygen、benzene、rankwidth、rubiks、sloane_database、mathics

### 商业/专有软件：magma、matlab、mathematica、maple、macaulay2、octave、scilab

### 仅 POSIX 的 Python 模块：ptyprocess

### 不适用/设计如此：32_bit、rpy2

## P3 - 文档/打包后续

- 全手册带图重建（SAGE_DOCS_PLOTS=1）只在代表性手册（en/constructions）与 ja/zh tutorial 上验证过；全部手册带图重建机器时间密集，未做。
- 打包仅有评估文档与 portable_sage.bat，尚无可搬移的打包产物或安装包（见 PACKAGING_ASSESSMENT.zh-CN.md）。
- 编译型 GAP 包模块需逐包 MSVC 重建；orb 重编尝试崩溃（0xC0000005），已回滚（见 STATUS 第 109 节）。

## P4 - 已归一化的 expected 失败（28 个文件，原因已记录）

即原有 22 个已知失败加上 batch3 新增项；记录在 doctest_baseline_expected.json，不会让 check_final 失败。它们仍未修复：仅 POSIX 模块（resource、cysignals.alarm）、缺失可选库（givaro、maxima 二进制）、Windows 路径/hash/ABI 差异。原因见该 JSON 与 STATUS/ENVIRONMENT/LIMITATIONS。

## 建议处理顺序

1. 栈溢出与访问冲突（P0）：各复现一个文件用调试器定位；它们解释了 64 个非 expected 失败中的 32 个。
2. complex_* 异常中止（P0）：单独运行并捕获退出路径。
3. 超时（P0/P1）：加大超时重跑，区分真实失败与机器时间。
4. givaro 相关失败（P1）：按 LINBOX_PORT_ASSESSMENT 启动 Givaro 单库 MSVC 移植。
5. 带图文档全量重建与可搬移打包（P3）。
