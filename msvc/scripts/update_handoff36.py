p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
if "STATUS 75" not in t:
    t = t.rstrip() + chr(10) + "- **任务板执行（STATUS 75）**：PDF 构建增加 LaTeX box-drawing 字符清洗（latexmk_lite.py 在跑引擎前把 U+2500-257F 换成 ASCII），解决 de/tutorial 之前的 U+250C Unicode 致命错误；de/tutorial 仍因 polyglossia.sty:2006（\g__xpg_unibidi_str 未定义，MiKTeX polyglossia/bidi 版本不匹配）失败，英文手册可正常构建。T20 驱动已带清洗器重启，PDF 计数 8/111。" + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("bullet appended")
else:
    print("already")
