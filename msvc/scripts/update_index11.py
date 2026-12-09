p = r"D:\sn\singular-port\BILINGUAL_INDEX.md"
t = open(p, encoding="utf-8").read()
line = "| [T79_PLOT_PDFS.md](T79_PLOT_PDFS.md) | [T79_PLOT_PDFS.zh-CN.md](T79_PLOT_PDFS.zh-CN.md) | plot-enabled English manual PDFs / 带图英文手册 PDF |\n"
if "T79_PLOT_PDFS" not in t:
    anchor = "| [T75_DOCTEST_DIFFERENCES.md](T75_DOCTEST_DIFFERENCES.md) | [T75_DOCTEST_DIFFERENCES.zh-CN.md](T75_DOCTEST_DIFFERENCES.zh-CN.md) | doctest difference triage and disposition / doctest 差异分类与处置 |\n"
    t = t.replace(anchor, anchor + line)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("index updated")
else:
    print("already")
