p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
bullet = "- **轮12（STATUS 117）**：T78 完成（子代理 libs-scout：8 项 feature 变 present：benzene/buckygen/plantri/rubiks/sloane_database/rpy2/mathics/kenzo；25 项仍 absent 并有分组原因；报告 T78_OPTIONAL_LIBS EN+zh）；T80 完成（STATUS 116，portable bundle + 模拟验证 PASS）；T72/T85 结论：大模数/大特征（>2^32）多项式环在 LLP64 下不可支持（FLINT cparent 32 位；NTL 大模数崩溃），cparent 64 位尝试已回滚并重建，LIMITATIONS + expected 31 项记录；T84 回归重跑 25 文件进行中（timeout 300）。"
if "轮12（STATUS 117" not in t:
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("HANDOFF updated")
else:
    print("already present")
