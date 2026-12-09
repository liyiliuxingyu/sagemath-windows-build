p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
if "STATUS 88" not in t:
    t = t.rstrip() + chr(10) + "- **任务板执行（STATUS 88）**：T02 已完成；T03 功能全部可用（置换群/libgap 值/打印/迭代/SGS），但 sage -t doctest 仍因 GAP 错误处理路径崩溃：已修复 GapElement.__getattr__ 未定义属性探测触发 GAP error（GAP_ValueGlobalVariable 预检查），剩余崩溃集中在多错误 GAP_EvalString（0xC0000028，error_handler 完成后 GAP_THROW 展开）；已强制 setjmp/_setjmp ABI 并重建 trycatch 相关内核对象与 libgap.dll。回归 T02/T03 功能脚本全过。详见 STATUS §88。" + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("bullet appended")
else:
    print("already")
