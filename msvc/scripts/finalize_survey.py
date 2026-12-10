import os

status = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\STATUS.md"
text = open(status, encoding="utf-8").read()
add = open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\status134.md", encoding="utf-8").read()
if "## 134. Remaining-issues sweep" not in text:
    open(status, "w", encoding="utf-8", newline="\n").write(text.rstrip() + "\n\n" + add)
    print("STATUS 134 appended")
else:
    print("STATUS 134 already present")

idx = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\BILINGUAL_INDEX.md"
it = open(idx, encoding="utf-8").read()
row = "| survey | [SURVEY_REMAINING_ISSUES.md](SURVEY_REMAINING_ISSUES.md) | [SURVEY_REMAINING_ISSUES.zh-CN.md](SURVEY_REMAINING_ISSUES.zh-CN.md) | 剩余问题调查与 multi-modular LLP64 修复 / remaining-issues sweep and multi-modular LLP64 fix |"
if "SURVEY_REMAINING_ISSUES" not in it:
    it = it.rstrip() + "\n" + row + "\n"
    open(idx, "w", encoding="utf-8", newline="\n").write(it)
    print("index updated")
else:
    print("index already has survey")

h = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\HANDOFF.md"
ht = open(h, encoding="utf-8").read()
bullet = "- **剩余问题排查（STATUS 134，SURVEY_REMAINING_ISSUES）**：按用户要求排查 T91 之后仍可修复处。**已修复** multi_modular 的 LLP64 截断 bug（mpz_set_si/mpz_init_set_si 32-bit long 截断 64-bit mod_int，导致分圆域 charpoly 乱码、is_diagonalizable=False、matrix2 中止）——新增 _mpz_set_mod_int（mpz_import 8 字节）替换 6 处；验证：MultiModularBasis prod 正确、charpoly=x^2+1、is_diagonalizable=True、multi_modular doctest 134 全过、CI PASS。GAP 接口 gap.py 198 测试全过。**剩余**：cysignals.alarm 缺失（~30 doctest 中断性测试失败，需移植或标记 not tested）；FFLAS/LinBox 缺失导致 matrix_rational_sparse/matrix_modn_dense_double 模块缺失；版本差异类 doctest（matrix hash、padic 基符号、Arb 求根、NTL 模数、traceback 格式、函数域 place 排序）；LLP64 大特征限制；5 个超时文件；25 项可选依赖缺失。详见双语报告 SURVEY_REMAINING_ISSUES.md/.zh-CN.md。"
if "SURVEY_REMAINING_ISSUES" not in ht:
    ht = ht.rstrip() + "\n" + bullet + "\n"
    open(h, "w", encoding="utf-8", newline="\n").write(ht)
    print("HANDOFF updated")
else:
    print("HANDOFF already updated")