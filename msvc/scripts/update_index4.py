p = r"D:\sn\singular-port\BILINGUAL_INDEX.md"
t = open(p, encoding="utf-8").read()
add = ""
if "T59_DOCTEST_CLASSIFICATION" not in t:
    add += "| [T59_DOCTEST_CLASSIFICATION.md](T59_DOCTEST_CLASSIFICATION.md) | [T59_DOCTEST_CLASSIFICATION.zh-CN.md](T59_DOCTEST_CLASSIFICATION.zh-CN.md) | full doctest baseline failure classification / 基线失败分类 |\n"
if add:
    anchor = "| [CAPABILITY_MATRIX.md](CAPABILITY_MATRIX.md) | [CAPABILITY_MATRIX.zh-CN.md](CAPABILITY_MATRIX.zh-CN.md) | generated feature matrix (EN) / 中文摘要 |\n"
    t = t.replace(anchor, anchor + add)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("index updated")
else:
    print("already")
