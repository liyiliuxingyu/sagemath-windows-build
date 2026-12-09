p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
if "STATUS 87" not in t:
    t = t.rstrip() + chr(10) + "- **任务板执行（STATUS 87）**：原生 libgap 已接入 Sage——数据符号 dllimport（GAP_DATA_EXTERN + -DGAP_USE_DLL_IMPORTS，49 处）根治 OutputTextString/ELM_LIST/permgroup 崩溃；14 个 gap-linked 扩展模块全部重建；sage -c 下 SymmetricGroup(4).order()=24、libgap Size(S5)=120、strong_generating_system 正常，T02 完成；T03 功能恢复但 sage -t doctest 子进程仍崩溃待查。详见 STATUS §87。" + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("bullet appended")
else:
    print("already")
