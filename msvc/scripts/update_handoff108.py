p = r'D:\\sn\\singular-port\\HANDOFF.md'
t = open(p, encoding='utf-8').read()
bullet = '- **T60 完成（STATUS 108，goal 轮2）**：factory 非确定性根因=factory RNG 用 time(0) 播种；已实现 `_factory_seed()`（ctypes 调 libSingular.dll 的 factoryseed，确定性种子序列 1,2,3...）于 multi_polynomial_libsingular.pyx 与 singular.py；并新增 **FLINT 3.5 fmpq_mpoly_factor 回退** `_flint_factor_qq()`（ctypes），覆盖 factory 算法失败的多元 QQ 输入。验证：目标多项式 50/50 正确且结果唯一确定，(x^2+y)*(y^2+x) 等全部正确，gap.py doctest 全过。注意：重编该 pyd 前必须先停掉正在跑的 doctest 批次（pyd 被占用会导致 LNK1104）。'
if 'T60 完成（STATUS 108' not in t:
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('HANDOFF updated')
else:
    print('already present')