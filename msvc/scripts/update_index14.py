p = r"D:\sn\singular-port\BILINGUAL_INDEX.md"
t = open(p, encoding="utf-8").read()
line = "| [T88_AV_FIXES.md](T88_AV_FIXES.md) | [T88_AV_FIXES.zh-CN.md](T88_AV_FIXES.zh-CN.md) | remaining access-violation fixes (NTL fallback) / 剩余访问冲突修复（NTL 回退） |\n"
if "T88_AV_FIXES" not in t:
    anchor = "| [T87_CRASH_FIXES.md](T87_CRASH_FIXES.md) | [T87_CRASH_FIXES.zh-CN.md](T87_CRASH_FIXES.zh-CN.md) | remaining stack-overflow crash fixes / 剩余栈溢出崩溃修复 |\n"
    t = t.replace(anchor, anchor + line)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("index updated")
else:
    print("already")
