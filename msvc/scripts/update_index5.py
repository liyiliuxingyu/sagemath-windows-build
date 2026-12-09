p = r"D:\sn\singular-port\BILINGUAL_INDEX.md"
t = open(p, encoding="utf-8").read()
line = "| [UNFINISHED_LIST.md](UNFINISHED_LIST.md) | [UNFINISHED_LIST.zh-CN.md](UNFINISHED_LIST.zh-CN.md) | residual unfinished work list / 未修完工作清单 |\n"
if "UNFINISHED_LIST" not in t:
    anchor = "| [T59_DOCTEST_CLASSIFICATION.md](T59_DOCTEST_CLASSIFICATION.md) | [T59_DOCTEST_CLASSIFICATION.zh-CN.md](T59_DOCTEST_CLASSIFICATION.zh-CN.md) | doctest baseline failure classification / doctest 基线失败分类 |\n"
    t = t.replace(anchor, anchor + line)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("index updated")
else:
    print("already")
