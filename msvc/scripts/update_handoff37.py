p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
if "STATUS 76" not in t:
    t = t.rstrip() + chr(10) + "- **任务板执行（STATUS 76）**：CLI 验证通过（sage --version -> 10.10；sage -c "integral(x*x,x); GF(16).order(); matrix.det()" -> 1/3*x^3, 16, -2，CLI_EXIT=0）；新增 HANDOVER.md（环境、激活、使用、已验证状态、已知限制、文档索引、后续步骤）。T20 PDF 后台继续。任务板 31/34，T02/T03/T28 阻塞见 BLOCKED_REPORT.md。" + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("bullet appended")
else:
    print("already")
