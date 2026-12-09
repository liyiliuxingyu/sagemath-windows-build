p = r"D:\\sn\\singular-port\\HANDOFF.md"
t = open(p, encoding="utf-8").read()
bullet = "- **新目标轮5（STATUS 127）**：T90 完成——D:\\sn\\portable-test 用 junction 新建 bundle 根并真实验证 launcher 路径解析（--portable-info 全部 OK、dry-run 正确）；新增 portable/verify_bundle.bat 集成 launcher 检查 + gftables（install 与 SAGE_LOCAL）+ ci_check check_final，**RESULT: PASS**。发现新回归：import sage.libs.gap 在当前机器 0xC0000005（dev checkout 同现；核心 CI PASS），阻塞从迁移根真实启动 Sage；已建 **T91 [P0]** 跟踪。任务板 **92/93**（仅剩 T91）。报告 T90_PORTABLE_VERIFY EN+zh 入索引。"
if "新目标轮5（STATUS 127" not in t:
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("HANDOFF updated")
else:
    print("already")
