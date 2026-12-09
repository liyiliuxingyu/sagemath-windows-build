p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
bullet = "- **新目标轮7（STATUS 129）**：T91 重大进展——port 的 eager GAP initialize()（libgap.pyx 末尾）是核心 Sage 崩溃根因；改为惰性初始化后 **from sage.all import * 稳定可用**、libgap import 可用、**完整 CI PASS**。剩余：首次真正使用 GAP（libgap.eval）仍在 GAP_Initialize 崩溃（pyd 内静态 argv/经 C shim 均崩；同调用从 ctypes 加载的普通 MSVC C DLL 在同一进程成功；noop 回调/argv 保活/去 dlopen/重建 libgap.dll/增删 DLL 目录均无效）。下一步：用 pre-T91 DLL 重新生成 libgap.lib 并重链 pyd，或干净重启复测；若仍失败 T91 连续 3 轮后按策略 blocked。任务板 92/93。"
if "新目标轮7（STATUS 129" not in t:
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("HANDOFF updated")
else:
    print("already")