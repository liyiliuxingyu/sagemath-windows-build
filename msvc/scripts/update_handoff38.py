p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
if "STATUS 77" not in t:
    t = t.rstrip() + chr(10) + "- **任务板执行（STATUS 77）**：任务板审计完成（31 completed / T02/T03/T28 open）；为 T03、T28 补充明确阻塞说明（共同根因 libgap 的 cygwin1.dll 依赖，证据 BLOCKED_REPORT.md、STATUS 64/67/71）；T11 为决策型任务已有一致结论。T20 PDF 后台继续。" + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("bullet appended")
else:
    print("already")
