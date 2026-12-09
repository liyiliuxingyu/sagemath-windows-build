p = r"D:\sn\singular-port\BILINGUAL_INDEX.md"
t = open(p, encoding="utf-8").read()
add = ""
if "LINBOX_PORT_ASSESSMENT" not in t:
    add += "| [LINBOX_PORT_ASSESSMENT.md](LINBOX_PORT_ASSESSMENT.md) | [LINBOX_PORT_ASSESSMENT.zh-CN.md](LINBOX_PORT_ASSESSMENT.zh-CN.md) | linbox/givaro/fflas assessment / 移植评估 |\n"
if "PACKAGING_ASSESSMENT" not in t:
    add += "| [PACKAGING_ASSESSMENT.md](PACKAGING_ASSESSMENT.md) | [PACKAGING_ASSESSMENT.zh-CN.md](PACKAGING_ASSESSMENT.zh-CN.md) | packaging/distribution assessment + portable launcher / 打包分发评估 |\n"
if add:
    anchor = "| [CAPABILITY_MATRIX.md](CAPABILITY_MATRIX.md) | [CAPABILITY_MATRIX.zh-CN.md](CAPABILITY_MATRIX.zh-CN.md) | generated feature matrix (EN) / 中文摘要 |\n"
    t = t.replace(anchor, anchor + add)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("index updated")
else:
    print("already")
