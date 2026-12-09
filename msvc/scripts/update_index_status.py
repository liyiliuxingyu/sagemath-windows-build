p = r"D:\sn\singular-port\BILINGUAL_INDEX.md"
t = open(p, encoding="utf-8").read()
row = "| [STATUS.en.md](STATUS.en.md) | [STATUS.md](STATUS.md) | English digest of the full Chinese engineering history / 完整中文工程史（英文摘要） |"
if "STATUS.en.md" not in t:
    t = t.replace("| [TASKS_REMAINING.md](TASKS_REMAINING.md) | Chinese 中文 | original numbered task list T01-T32 |\n",
                  "| [TASKS_REMAINING.md](TASKS_REMAINING.md) | Chinese 中文 | original numbered task list T01-T32 |\n" + row + "\n")
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("index updated with STATUS pair")
else:
    print("already")
