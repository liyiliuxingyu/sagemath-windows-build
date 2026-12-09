p = r"D:\sn\singular-port\BILINGUAL_INDEX.md"
t = open(p, encoding="utf-8").read()
line = "| [PORTABLE_BUNDLE.md](PORTABLE_BUNDLE.md) | [PORTABLE_BUNDLE.zh-CN.md](PORTABLE_BUNDLE.zh-CN.md) | portable bundle layout/steps/verification / 可搬移打包布局、步骤与验证 |\n"
if "PORTABLE_BUNDLE" not in t:
    anchor = "| [PACKAGING_ASSESSMENT.md](PACKAGING_ASSESSMENT.md) | [PACKAGING_ASSESSMENT.zh-CN.md](PACKAGING_ASSESSMENT.zh-CN.md) | packaging/distribution assessment + portable launcher / 打包分发评估 |\n"
    t = t.replace(anchor, anchor + line)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("index updated")
else:
    print("already")
