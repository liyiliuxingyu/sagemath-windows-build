p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
bullet = "- **新目标轮2（STATUS 124）**：T87 完成——最后 2 个 0xC0000409 崩溃修复：bernoulli_mod_p 改用 FLINT GF(p) 多项式环替代不稳定 NTL ZZ_pX（p=3..20011 验证 + doctest 全过）；fraction_field_element 修复——MPolynomial_libsingular.gcd 对 QQ/ZZ 多元多项式先走 FLINT fmpq/fmpz_mpoly_gcd（ctypes），singclap_gcd abort 消除，分式约分正常、doctest 全过。基线 **ok 226、crash-stack 0**、expected 16、test-fail 18、timeout 5、aborted 7、crash-av 10；CI PASS。报告 T87_CRASH_FIXES EN+zh 入索引。剩余任务 T88（10 个 AV）、T89（GAP 编译包）、T90（可搬移打包实测）。"
if "新目标轮2（STATUS 124" not in t:
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("HANDOFF updated")
else:
    print("already")
