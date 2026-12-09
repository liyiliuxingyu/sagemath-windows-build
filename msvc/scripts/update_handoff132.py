p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
bullet = "- **选项3执行（STATUS 132）**：按用户选择全量重建 GAP kernel/headers——clang-cl 重编全部 GAP 源码、链新 libgap.dll/lib，修正 staged config.h（Cygwin→MSVC 配置），全量重编 sage.libs.gap 并复制新 DLL。结果：新 kernel 在 ctypes/最小 Cython 变体下 init+eval 成功；Sage 核心 sage.all 正常、libgap import 正常、**完整 CI PASS（90.7s）**；但真实 util.initialize() 仍 0xC0000005。结论：重建保持了 kernel/header 一致性（保留成果）但未解决 T91；崩溃依赖调用上下文。下一步建议：**干净重启后复测**（选项1）；否则顶层 sitecustomize/launcher 初始化或接受 GAP 为不支持接口。任务板 92/93。"
if "选项3执行（STATUS 132" not in t:
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("HANDOFF updated")
else:
    print("already")