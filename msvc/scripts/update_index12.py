p = r"D:\sn\singular-port\BILINGUAL_INDEX.md"
t = open(p, encoding="utf-8").read()
line = "| [T86_GIVARO_INTEGRATION.md](T86_GIVARO_INTEGRATION.md) | [T86_GIVARO_INTEGRATION.zh-CN.md](T86_GIVARO_INTEGRATION.zh-CN.md) | Givaro library integration into Sage / Givaro 库接入 Sage |\n"
if "T86_GIVARO_INTEGRATION" not in t:
    anchor = "| [T79_PLOT_PDFS.md](T79_PLOT_PDFS.md) | [T79_PLOT_PDFS.zh-CN.md](T79_PLOT_PDFS.zh-CN.md) | plot-enabled English manual PDFs / 带图英文手册 PDF |\n"
    t = t.replace(anchor, anchor + line)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("index updated")
else:
    print("already")
