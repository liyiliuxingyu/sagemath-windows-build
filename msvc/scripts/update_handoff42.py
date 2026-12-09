p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
if "STATUS 81" not in t:
    t = t.rstrip() + chr(10) + "- **任务板执行（STATUS 81）**：新增 DELIVERABLES.md（全部报告/验证日志/工具脚本索引 + 状态与根因摘要）；最终一致性核查通过（关键交付物齐全、STATUS §75-81、HANDOFF 同步、任务板快照 34 项 31 completed）；T20 当前 13/111（磁盘 14 PDF），正在构建 en/thematic_tutorials。goal：active，roundsStarted=39/40，最后一轮将记录 blocked 评估。" + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("bullet appended")
else:
    print("already")
