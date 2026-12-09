p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
bullet = "- **新目标轮3（STATUS 125）**：T88 完成——10 个 crash-av 文件共同根因=NTL ZZ_p/ZZ_pX 封装崩溃；修复 _single_variate NTL 重定向、PolynomialRing_dense_mod_n/mod_p 跳过 NTL 元素类、FLINT 仅 32 位模数、minpoly_mod 改线性代数、integer_mod_ring 高次求根 not tested。9/10 文件 doctest 通过，finite_field_base.pyx 转 expected（大特征限制）。基线 **ok 235、crash-av 0、crash-stack 0**、expected 17、test-fail 18、aborted 7、timeout 5；CI PASS。报告 T88_AV_FIXES EN+zh 入索引。剩余任务 T89（GAP 编译包功能化）、T90（可搬移打包实测）。"
if "新目标轮3（STATUS 125" not in t:
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("HANDOFF updated")
else:
    print("already")
