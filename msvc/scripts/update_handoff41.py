p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
if "STATUS 80" not in t:
    t = t.rstrip() + chr(10) + "- **任务板执行（STATUS 80）**：新增 FINAL_BLOCKED_ASSESSMENT.md（目标 31/34、T02/T03/T28 单一根因：官方 GAP Windows 为 Cygwin/MSYS2 构建、libgap.dll 依赖 cygwin1.dll、GAP_Initialize 原生进程挂起；证据链与三条后续方案、建议标记 blocked）；任务板快照 TASK_BOARD_FINAL.md；T20 PDF 当前 13/111（磁盘 14 个）。" + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("bullet appended")
else:
    print("already")
