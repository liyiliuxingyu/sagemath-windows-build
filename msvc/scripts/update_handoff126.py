p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
bullet = "- **新目标轮4（STATUS 126）**：T89 完成——Gauss MSVC kernel 扩展可加载但唯一 C 函数崩溃（kernel 宏/DLL ABI 失配）；归档 gauss.so.msvc，包改用纯 GAP 回退，LoadPackage true、核心稀疏矩阵运算验证一致，包自测 5/10 通过其余无崩溃；atlasrep 因 orb kernel 模块失败仍 absent（同类问题）；deepthought/hap 需外部程序。报告 T89_GAP_MODULES EN+zh 入索引。剩余任务 T90（可搬移打包实测）。"
if "新目标轮4（STATUS 126" not in t:
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("HANDOFF updated")
else:
    print("already")
