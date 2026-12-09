p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
if "STATUS 79" not in t:
    t = t.rstrip() + chr(10) + "- **任务板执行（STATUS 79）**：生成 TASK_BOARD_FINAL.md（34 项，31 completed / T02/T03/T28 open）；T20 驱动在 pdflatex + 扩展清洗器下已建 13/111（磁盘 14 个 PDF），失败项跳过重试；剩余仅 GAP 三项阻塞（BLOCKED_REPORT.md）。" + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("bullet appended")
else:
    print("already")
