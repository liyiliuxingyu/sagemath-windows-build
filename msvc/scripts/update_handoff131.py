p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
bullet = "- **新目标轮9（STATUS 131）**：T91 继续阻塞——尝试 plain-Python bootstrap（ctypes + 128MB 线程）：**脚本顶层调用成功**（GAP init+eval 正常），但在 **sage.libs.gap 包导入期间调用崩溃**、从 **util.initialize() 的 Cython 帧调用也崩溃**；所有 bootstrap 代码已回退，仅保留 **lazy GAP init**（移除 libgap.pyx eager initialize，恢复 sage.all）。当前验证：import libgap OK、sage.all OK、**完整 CI PASS**（check_final 89.1s）。阻塞条件（round 3 起持续）：GAP_Initialize 仅在 Cython/包导入上下文崩。解除需：①干净重启复测；②从真正顶层 Python 入口（sitecustomize/launcher）初始化 GAP；③用 port 工具链重建 GAP kernel/headers。任务板 92/93。"
if "新目标轮9（STATUS 131" not in t:
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("HANDOFF updated")
else:
    print("already")