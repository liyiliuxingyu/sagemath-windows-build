p = r"D:\sn\singular-port\HANDOFF.md"
lines = open(p, encoding="utf-8").read().split(chr(10))
out = []
done = False
for line in lines:
    out.append(line)
    if line.startswith("- **任务板执行（STATUS 70）**") and not done:
        out.append("- **任务板执行（STATUS 71）**：**T32 完成**——CAPABILITY_MATRIX.md（139 features：91 present/46 absent/1 error）+ capability_matrix.json + 生成脚本；含 ECL/Maxima/GAP/ConPTY/PDF/doctest/任务板快照。任务板 31/34，剩余 T02/T03（GAP 官方 Windows 包依赖 cygwin1.dll，原生进程不可用）与 T28（依赖 T02）。")
        done = True
t = chr(10).join(out)
anchor = "- **maxima_lib（STATUS 70）**"
pit = "- **能力矩阵（STATUS 71）**：meson editable 安装下 sage.features.all_features() 的 pkgutil 枚举返回 0，需直接从 src/sage/features/*.py 逐个 import 并调用 all_features()；生成脚本 build_capability.py + format_capability.py。" + chr(10)
if anchor in t and "能力矩阵（STATUS 71）" not in t:
    t = t.replace(anchor, pit + anchor, 1)
    print("pitfall added")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("HANDOFF updated, bullet:", done)
