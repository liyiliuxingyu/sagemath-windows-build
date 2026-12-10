import os
def append(path, text):
    cur = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
    first = text.strip().split("\n")[0].strip()
    if first and first in cur:
        print("already:", os.path.basename(path)); return
    with open(path, "a", encoding="utf-8", newline="\n") as fh:
        fh.write("\n" + text + "\n")
    print("appended:", os.path.basename(path))
en = """
### Update (T87): remaining stack-overflow crashes fixed

The last two 0xC0000409 doctest crashes are fixed: bernoulli_mod_p now uses a
FLINT polynomial ring instead of the unstable NTL ZZ_pX wrapper, and
multivariate gcd over QQ/ZZ falls back to FLINT (fmpq_mpoly/fmpz_mpoly) when
singclap_gcd aborts.  The crash-stack category is now empty.  NTL ZZ_pX
coefficient assignment remains unusable on this build (still visible in
multi_polynomial_libsingular's expected doctests).
"""
zh = """
### 更新（T87）：剩余栈溢出崩溃已修复

最后两个 0xC0000409 doctest 崩溃已修复：bernoulli_mod_p 改用 FLINT 多项式环，
不再使用不稳定的 NTL ZZ_pX 封装；QQ/ZZ 多元 gcd 在 singclap_gcd abort 时回退
FLINT（fmpq_mpoly/fmpz_mpoly）。崩溃类别（crash-stack）已清零。该构建下
NTL ZZ_pX 系数赋值仍不可用（multi_polynomial_libsingular 的 expected doctest 中可见）。
"""
append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\LIMITATIONS.md", en)
append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\LIMITATIONS.zh-CN.md", zh)
