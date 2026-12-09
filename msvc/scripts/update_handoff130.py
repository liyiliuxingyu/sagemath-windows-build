p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
bullet = "- **新目标轮8（STATUS 130，T91 blocked）**：T91 收束——eager GAP init 移除后 **sage.all 稳定、完整 CI PASS**；剩余 GAP 崩溃被窄化为「GAP_Initialize 仅在 Cython 扩展模块帧内调用时 0xC0000005」：同一调用从普通 C DLL/ctypes/模块级 Python 均成功（含已 import sage.all/util 之后）。已排除回调、argv 生命周期、dlopen、libgap.dll 重建、import lib、libgmp、DLL 目录、cysignals、内存、gaprc、包扫描。连续 3 轮（rounds 3-5）同一阻塞条件，按策略标记 goal blocked。解除条件：①干净重启后复测；②把 GAP 初始化移到普通 C helper（已验证可行）并传原始函数指针回调；③用与 port 相同工具链重建 GAP kernel/headers。其余全部验证：CI PASS、bundle verify PASS、doctest ok 235/expected 17、capability 114/139。任务板 92/93（T91 in_progress）。"
if "新目标轮8（STATUS 130" not in t:
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("HANDOFF updated")
else:
    print("already")