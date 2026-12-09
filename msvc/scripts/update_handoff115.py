p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
bullet = "- **轮10（STATUS 115）**：T83 完成——install_gftables.py/.bat 可复现安装 146 个 factory GF 表到 SAGE_LOCAL/share/singular 与 install 路径；singular.pyx 优先 SAGE_LOCAL 解析（ctypes set_gftable_dir 保活）；run_verify 自动调用；文档 EN+zh 更新；验证 holo differentials 正常。T76 完成（子代理）：Givaro 4.2.0 核心 36/36 TU 用 clang-cl/MSVC 编译成功，静态库 847KB，验收测试全过，报告 T76_GIVARO_REPORT EN+zh。T84 回归重跑 28 个原崩溃文件（tag t71fix）进行中。"
if "轮10（STATUS 115" not in t:
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("HANDOFF updated")
else:
    print("already present")
