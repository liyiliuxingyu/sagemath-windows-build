p = r"D:\sn\singular-port\BILINGUAL_INDEX.md"
t = open(p, encoding="utf-8").read()
line = "| [T78_OPTIONAL_LIBS.md](T78_OPTIONAL_LIBS.md) | [T78_OPTIONAL_LIBS.zh-CN.md](T78_OPTIONAL_LIBS.zh-CN.md) | optional-library screening results / 可选库筛查结果 |\n"
if "T78_OPTIONAL_LIBS" not in t:
    anchor = "| [T76_GIVARO_REPORT.md](T76_GIVARO_REPORT.md) | [T76_GIVARO_REPORT.zh-CN.md](T76_GIVARO_REPORT.zh-CN.md) | Givaro MSVC build report / Givaro MSVC 构建报告 |\n"
    t = t.replace(anchor, anchor + line)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("index updated")
else:
    print("already")
