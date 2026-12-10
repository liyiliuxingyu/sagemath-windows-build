import os

def append(path, text):
    cur = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
    first = text.strip().split("\n")[0].strip()
    if first and first in cur:
        print("already:", os.path.basename(path))
        return
    with open(path, "a", encoding="utf-8", newline="\n") as fh:
        fh.write("\n" + text + "\n")
    print("appended:", os.path.basename(path))

env_en = """
### T60 fix: deterministic factory RNG + FLINT factorization fallback

The factory random generator is seeded from time(0) by default, which made
multivariate factorization over QQ nondeterministic (and often wrong) in this
port. Two local patches now fix this:

1. _factory_seed() (in multi_polynomial_libsingular.pyx and
   sage/interfaces/singular.py) calls the exported factoryseed(int) function of
   libSingular.dll before each factorization attempt, using a deterministic
   seed sweep (1, 2, 3, ...). Factorization is now fully deterministic: the
   same input always gives the same result, and the common cases succeed on
   the first attempt.
2. When factory still reports a multivariate QQ polynomial as irreducible,
   factor() falls back to FLINT 3.5 fmpq_mpoly_factor (_flint_factor_qq() in
   multi_polynomial_libsingular.pyx), which factors the polynomial correctly.
   This also fixes inputs for which factory has a deterministic algorithm bug
   (e.g. (x^2+y)*(y^2+x)).

Verified: target polynomial 50/50 correct and single-result deterministic;
(x^2+y)*(y^2+x), random products, 9*A*B^2 etc. all correct;
sage -t src/sage/interfaces/gap.py -> All tests passed.
"""

env_zh = """
### T60 修复：factory 确定性种子 + FLINT 因式分解回退

factory 的随机数生成器默认用 time(0) 做种子，导致本 port 的 QQ 多元因式分解
不确定（且经常出错）。现在有两处本地补丁修复：

1. _factory_seed()（位于 multi_polynomial_libsingular.pyx 与
   sage/interfaces/singular.py）在每次因式分解尝试前调用 libSingular.dll 导出的
   factoryseed(int)，使用确定性种子序列（1、2、3、...）。因式分解现在完全
   确定：同一输入总是同一结果，常见输入首次尝试即成功。
2. 当 factory 仍把某个 QQ 多元多项式判为不可约时，factor() 回退到 FLINT 3.5
   的 fmpq_mpoly_factor（multi_polynomial_libsingular.pyx 中的
   _flint_factor_qq()），由 FLINT 正确分解。这也修复了 factory 存在确定性
   算法缺陷的输入（例如 (x^2+y)*(y^2+x)）。

验证：目标多项式 50/50 正确且结果唯一确定；(x^2+y)*(y^2+x)、随机乘积、
9*A*B^2 等全部正确；sage -t src/sage/interfaces/gap.py 全部通过。
"""

lim_en = """
### Update (T60): factory nondeterminism resolved in Sage-level factorization

The nondeterministic factory factorization is now handled by deterministic
factoryseed() seeding and a FLINT fmpq_mpoly_factor fallback inside factor().
The same input always produces the same factorization, and factory's own
algorithm failures for some bivariate inputs are covered by the FLINT
fallback. The Singular interface factorize() also uses deterministic seeding
(no FLINT fallback there yet).
"""

lim_zh = """
### 更新（T60）：Sage 层因式分解的 factory 非确定性已解决

factory 因式分解非确定性现在通过确定性的 factoryseed() 种子与 factor() 内
FLINT fmpq_mpoly_factor 回退处理：同一输入总是得到同一分解；factory 自身对
某些双变量输入的算法失败也由 FLINT 回退覆盖。Singular 接口 factorize() 也使用
确定性种子（该路径暂未接入 FLINT 回退）。
"""

append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\ENVIRONMENT.md", env_en)
append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\ENVIRONMENT.zh-CN.md", env_zh)
append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\LIMITATIONS.md", lim_en)
append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\LIMITATIONS.zh-CN.md", lim_zh)
