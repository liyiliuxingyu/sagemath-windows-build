p = r"D:\sn\singular-port\BILINGUAL_INDEX.md"
t = open(p, encoding="utf-8").read()
line = "| [T87_CRASH_FIXES.md](T87_CRASH_FIXES.md) | [T87_CRASH_FIXES.zh-CN.md](T87_CRASH_FIXES.zh-CN.md) | remaining stack-overflow crash fixes / 剩余栈溢出崩溃修复 |\n"
if "T87_CRASH_FIXES" not in t:
    anchor = "| [T86_GIVARO_INTEGRATION.md](T86_GIVARO_INTEGRATION.md) | [T86_GIVARO_INTEGRATION.zh-CN.md](T86_GIVARO_INTEGRATION.zh-CN.md) | Givaro library integration into Sage / Givaro 库接入 Sage |\n"
    t = t.replace(anchor, anchor + line)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("index updated")
else:
    print("already")
