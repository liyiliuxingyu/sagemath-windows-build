p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
bullet = "- **轮6（STATUS 122，任务板完成）**：T79 完成——9 本英文手册以 SAGE_DOCS_PLOTS=1 重建，**BATCH_FAILURES 0 []**，图片嵌入验证（thematic 68、prep 18、constructions 1 等），PDF 全部生成；T79_PLOT_PDFS EN+zh 入索引。**任务板 87/87 全部完成（T51–T85）**；最终 CI **PASS**（doctor 0.6s / verify_quick 40.5s / check_final 123.2s，失败仅 expected）。状态：doctest 基线 ok 218 / expected 15(state)/21(JSON) / 分类残留（crash-stack 2、crash-av 10、timeout 7、aborted 7、test-fail 23）；能力矩阵 139/114/25/0。"
if "任务板 87/87 全部完成" not in t:
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("HANDOFF updated")
else:
    print("already")
