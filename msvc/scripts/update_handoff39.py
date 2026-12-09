p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
if "STATUS 78" not in t:
    t = t.rstrip() + chr(10) + "- **任务板执行（STATUS 78）**：LaTeX 清洗器扩展（NFC 归一化 + 去除组合音标 U+0300-036F）；验证 en/developer 在 SAGE_LATEX_ENGINE=pdflatex 下构建成功（343s）。T20 驱动已重启以重试失败项，PDF 计数 14+/111；非英文手册仍受 MiKTeX polyglossia.sty:2006 版本问题阻塞。" + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("bullet appended")
else:
    print("already")
