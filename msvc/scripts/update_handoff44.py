p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
if "原生 MSVC libgap" not in t:
    t = t.rstrip() + chr(10) + "- **路线A进展（原生 MSVC libgap）**：D:\sn\winports\gap-msvc 下用 clang-cl + MSVC link 成功构建 **libgap.dll（2,079,232 字节，1669 导出）**，不再依赖 cygwin1.dll；GAP_Initialize 已能开始加载 GAP 库，当前卡在 lib/type.g:344（'List Element: <list>[1] must have an assigned value'）后 0xC0000028。详见 STATUS §83；下一步调试 bootstrap 后重建 Sage libgap 扩展模块。" + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("bullet appended")
else:
    print("already")
