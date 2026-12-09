p = r"D:\sn\singular-port\BILINGUAL_INDEX.md"
t = open(p, encoding="utf-8").read()
line = "| [T89_GAP_MODULES.md](T89_GAP_MODULES.md) | [T89_GAP_MODULES.zh-CN.md](T89_GAP_MODULES.zh-CN.md) | compiled GAP package modules: ABI conclusion and Gauss fallback / GAP 编译包模块：ABI 结论与 Gauss 回退 |\n"
if "T89_GAP_MODULES" not in t:
    anchor = "| [T88_AV_FIXES.md](T88_AV_FIXES.md) | [T88_AV_FIXES.zh-CN.md](T88_AV_FIXES.zh-CN.md) | remaining access-violation fixes (NTL fallback) / 剩余访问冲突修复（NTL 回退） |\n"
    t = t.replace(anchor, anchor + line)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("index updated")
else:
    print("already")
