p = r"D:\sn\singular-port\HANDOFF.md"
lines = open(p, encoding="utf-8").read().split(chr(10))
out = []
done = False
for line in lines:
    out.append(line)
    if line.startswith("- **任务板执行（STATUS 47）**") and not done:
        out.append("- **任务板执行（STATUS 48）**：T12b libhomfly 移植完成（conda-forge libhomfly 1.05 解包，meson win32 declare_dependency，构建 homfly.pyd；homfly.dll+gc.dll 安装到 env Library\\bin；feature True、homfly_polynomial_dict 正确；homfly_str 在 Windows DLL 中崩溃已在 pyx 中 guard；高层 Link.homfly_polynomial 仍被 GAP 阻塞）。libbraiding 转 T13。")
        done = True
t = chr(10).join(out)
anchor = "- **LaTeX PDF 修复（STATUS 47）**"
pit = ("- **libhomfly（STATUS 48）**：conda-forge libhomfly 的 homfly.dll 依赖 gc.dll（Boehm GC），两者都要放进 env\\Library\\bin；homfly_str 在 Windows 构建中会 stack buffer overrun，必须用 homfly_polynomial_dict（Sage Link 内部就是这么用的）；Link.homfly_polynomial 的高层 API 还依赖 GAP（braid/FreeGroup/libgap）。" + chr(10))
if anchor in t and "libhomfly（STATUS 48）" not in t:
    t = t.replace(anchor, pit + anchor, 1)
    print("pitfall added")
else:
    print("pitfall skipped")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("HANDOFF updated, bullet:", done)
