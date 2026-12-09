p = r"D:\sn\singular-port\BILINGUAL_INDEX.md"
t = open(p, encoding="utf-8").read()
line = "| [T76_GIVARO_REPORT.md](T76_GIVARO_REPORT.md) | [T76_GIVARO_REPORT.zh-CN.md](T76_GIVARO_REPORT.zh-CN.md) | Givaro MSVC build report / Givaro MSVC 构建报告 |\n"
if "T76_GIVARO_REPORT" not in t:
    anchor = "| [T59_DOCTEST_CLASSIFICATION.md](T59_DOCTEST_CLASSIFICATION.md) | [T59_DOCTEST_CLASSIFICATION.zh-CN.md](T59_DOCTEST_CLASSIFICATION.zh-CN.md) | doctest baseline failure classification / doctest 基线失败分类 |\n"
    t = t.replace(anchor, anchor + line)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("index updated")
else:
    print("already")
