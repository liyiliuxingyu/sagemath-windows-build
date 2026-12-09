p = r"D:\sn\singular-port\BILINGUAL_INDEX.md"
t = open(p, encoding="utf-8").read()
line = "| [T77_GAP_MODULES.md](T77_GAP_MODULES.md) | [T77_GAP_MODULES.zh-CN.md](T77_GAP_MODULES.zh-CN.md) | compiled GAP package modules (MSVC) report / GAP 编译型包模块报告 |\n"
if "T77_GAP_MODULES" not in t:
    anchor = "| [T78_OPTIONAL_LIBS.md](T78_OPTIONAL_LIBS.md) | [T78_OPTIONAL_LIBS.zh-CN.md](T78_OPTIONAL_LIBS.zh-CN.md) | optional-library screening results / 可选库筛查结果 |\n"
    t = t.replace(anchor, anchor + line)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("index updated")
else:
    print("already")
