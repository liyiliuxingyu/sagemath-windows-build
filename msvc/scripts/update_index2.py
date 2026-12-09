p = r"D:\sn\singular-port\BILINGUAL_INDEX.md"
t = open(p, encoding="utf-8").read()
add = ""
if "TASKS_REMAINING.en.md" not in t:
    add += "| [TASKS_REMAINING.en.md](TASKS_REMAINING.en.md) | [TASKS_REMAINING.md](TASKS_REMAINING.md) | original T01-T32 task list (English digest) / 原始 T01-T32 任务清单（英文摘要） |\n"
if "CAPABILITY_MATRIX.zh-CN.md" not in t:
    add += "| [CAPABILITY_MATRIX.md](CAPABILITY_MATRIX.md) | [CAPABILITY_MATRIX.zh-CN.md](CAPABILITY_MATRIX.zh-CN.md) | generated feature matrix (EN) / 中文摘要 |\n"
if add:
    anchor = "| [STATUS.en.md](STATUS.en.md) | [STATUS.md](STATUS.md) | English digest of the full Chinese engineering history / 完整中文工程史（英文摘要） |\n"
    t = t.replace(anchor, anchor + add)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("index updated")
else:
    print("already")
