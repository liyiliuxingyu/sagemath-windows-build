# T87 - 剩余栈溢出崩溃修复（bernoulli_mod_p、fraction_field_element）

中文翻译版。英文原版：[T87_CRASH_FIXES.md](T87_CRASH_FIXES.md)。

T84 之后仍剩 2 个 0xC0000409 崩溃文件：bernoulli_mod_p.pyx 与 fraction_field_element.pyx。
两者现已修复并通过 doctest。

## bernoulli_mod_p.pyx - 用 FLINT 替代 NTL ZZ_pX
- 复现：`bernoulli_mod_p(5)` 先打印 NTL 的 “ZZ_p constructor called while modulus undefined”，
  随后以 0xC0000409 终止。该 conda/MSVC 构建中的 NTL ZZ_pX 封装不稳定
  （`ntl.ZZ_pX([1,2,3], c)` 本身也会访问冲突崩溃）。
- 修复（port 本地补丁）：O(p log p) NTT 算法中的 G(X)、J(X) 改为在 FLINT 支撑的
  Sage 多项式环中构造 GF(p) 上的多项式，不再使用 NTL ZZ_pX。
- 验证：p = 3,5,7,37,1009,20011 均与 `bernoulli(n) % p` 一致并通过
  `verify_bernoulli_mod_p`；p=1009 用时 0.10s，p=20011 用时 0.04s；
  bernoulli_mod_p.pyx doctest：**All tests passed**。

## fraction_field_element.pyx - FLINT gcd fallback
- 复现：QQ 上多元多项式 `f / (x[1] + x[2])` 在分式约分时于 `singclap_gcd` 内
  abort（SIGABRT/0xC0000409）；单独 `gcd(x0+x1-2*x1*x2, x1+x2)` 也 abort。
- 修复（port 本地补丁）：`MPolynomial_libsingular.gcd` 对多元多项式先尝试 FLINT
  `fmpq_mpoly_gcd`（QQ）/ `fmpz_mpoly_gcd`（ZZ），通过 ctypes 调用；失败再回退
  singclap_gcd。
- 验证：QQ/ZZ gcd、QQ 分式约分与 Frac(ZZ['x,y,z']) 均正常；
  fraction_field_element.pyx doctest：**All tests passed**。

## 文件
- src/sage/rings/bernoulli_mod_p.pyx
- src/sage/rings/polynomial/multi_polynomial_libsingular.pyx
  （新增 _flint_gcd_qq / _flint_gcd_zz 辅助函数）
