p = r"D:\sn\singular-port\BILINGUAL_INDEX.md"
t = open(p, encoding="utf-8").read()
line = "| [T90_PORTABLE_VERIFY.md](T90_PORTABLE_VERIFY.md) | [T90_PORTABLE_VERIFY.zh-CN.md](T90_PORTABLE_VERIFY.zh-CN.md) | portable bundle real relocation test and verification integration / 可搬移打包真实迁移测试与验证集成 |\n"
if "T90_PORTABLE_VERIFY" not in t:
    anchor = "| [T89_GAP_MODULES.md](T89_GAP_MODULES.md) | [T89_GAP_MODULES.zh-CN.md](T89_GAP_MODULES.zh-CN.md) | compiled GAP package modules: ABI conclusion and Gauss fallback / GAP 编译包模块：ABI 结论与 Gauss 回退 |\n"
    t = t.replace(anchor, anchor + line)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("index updated")
else:
    print("already")
