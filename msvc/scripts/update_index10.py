p = r"D:\sn\singular-port\BILINGUAL_INDEX.md"
t = open(p, encoding="utf-8").read()
line = "| [T75_DOCTEST_DIFFERENCES.md](T75_DOCTEST_DIFFERENCES.md) | [T75_DOCTEST_DIFFERENCES.zh-CN.md](T75_DOCTEST_DIFFERENCES.zh-CN.md) | doctest difference triage and disposition / doctest 差异分类与处置 |\n"
if "T75_DOCTEST_DIFFERENCES" not in t:
    anchor = "| [T77_GAP_MODULES.md](T77_GAP_MODULES.md) | [T77_GAP_MODULES.zh-CN.md](T77_GAP_MODULES.zh-CN.md) | compiled GAP package modules (MSVC) report / GAP 编译型包模块报告 |\n"
    t = t.replace(anchor, anchor + line)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("index updated")
else:
    print("already")
