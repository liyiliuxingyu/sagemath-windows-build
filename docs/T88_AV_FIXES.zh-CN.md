# T88 - 剩余访问冲突修复（NTL fallback）

中文翻译版。英文原版：[T88_AV_FIXES.md](T88_AV_FIXES.md)。

剩余 10 个 crash-av 文件有共同根因：**该原生 Windows 构建中的 NTL 多项式实现不可用**
（ZZ_p/ZZ_pX 封装在构造系数时立即访问冲突崩溃——与 T87 中 bernoulli_mod_p 的缺陷相同）。

## 崩溃链
- `PolynomialRing(GF(p), 'x')`（或 `PolynomialRing(Zmod(N), 'x')`）选择了 NTL 元素类
  （`Polynomial_dense_mod_p`、`Polynomial_dense_modn_ntl_*` 等）
- 环初始化时 `_coerce_map_from_base_ring()` 调用 `gen()`，构造第一个 NTL 多项式 → AV（0xC0000005）
- 任何创建此类环的代码路径都会崩溃：
  - `FiniteFieldElement.minpoly_over()` / `minpoly()`
  - `DrinfeldModule(...)`（需要在基域上构造极小多项式）
  - `PolynomialRing(Integers(超大模数), 'x')`

## 修复（port 本地补丁）
1. `polynomial_ring_constructor._single_variate`：Windows 上显式 `implementation='NTL'` 重定向到默认（FLINT/generic）。
2. `polynomial_ring.PolynomialRing_dense_mod_n.__init__`：Windows 上跳过 NTL 元素类，超大模数多项式环回退到 generic 元素类，而不是崩溃。
3. `polynomial_zmod_flint.Polynomial_zmod_flint.minpoly_mod`：不再创建 NTL 环；改用素域上的线性代数计算剩余类的极小多项式
   （与文档示例 `x^3 + 34*x^2 + 125*x + 95` 验证一致）。

## 验证
- `(x^5 - 3).minpoly_mod(x^3 + 5*x - 1)` 等于文档值。
- `GF(101^2).gen().minpoly_over(GF(101))` 正常；幂情形返回文档值 `x^2 + 95*x + 1`。
- `DrinfeldModule(GF(11)['T'], [z, 0, 0, 1])` 构造成功。
- `PolynomialRing(Zmod(668 位素数乘积), 'x')` 构造成功（generic）。
- 10 个 crash-av 文件的 doctest 重跑（tag t88）见 t88_regression.log。
