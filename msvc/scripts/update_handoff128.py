p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
bullet = "- **新目标轮6（STATUS 128）**：T91（GAP/libgap 导入崩溃）调查第一轮——已定位崩溃在 import libgap 时由 util.initialize() 调用的 **GAP_Initialize**（audit-hook trace 最后 import 为 saved_workspace）；已排除 libgap.dll 版本/gauss 包/fresh DOT_SAGE/SAGE_GAP_MEMORY/sage.gaprc/pkg 元数据扫描/libgmp 兄弟 DLL/BLAS 线程/GC/malloc 模式；ctypes 加载 pyd+DLL 正常、gap-msvc gap.exe 正常、bare-Python 同 argv GAP_Initialize 正常（即使先 import Sage 模块）；崩溃非确定（少数慢速运行成功）。下一步：重建 libgap.dll（T77 脚本）、带 Sage 回调的迷你 Cython 复现、必要时干净重启复测。任务板 **92/93**（T91 in progress）。"
if "新目标轮6（STATUS 128" not in t:
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("HANDOFF updated")
else:
    print("already")