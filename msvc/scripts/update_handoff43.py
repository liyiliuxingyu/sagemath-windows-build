p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
if "STATUS 82" not in t:
    t = t.rstrip() + chr(10) + "- **任务板执行（STATUS 82，最终）**：目标 40 轮结束，任务板 31/34（T02/T03/T28 为外部阻塞），核心功能/验证/文档/交付物索引（DELIVERABLES.md）齐备；T20 PDF 驱动已停止（磁盘 14 个 PDF，13/111 本轮构建成功）；goal 以 blocked 状态收尾，原因见 FINAL_BLOCKED_ASSESSMENT.md（官方 GAP Windows 为 Cygwin/MSYS2 构建，原生进程无法初始化 libgap）。" + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("bullet appended")
else:
    print("already")
