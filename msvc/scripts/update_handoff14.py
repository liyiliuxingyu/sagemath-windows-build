p = r"D:\sn\singular-port\HANDOFF.md"
lines = open(p, encoding="utf-8").read().split(chr(10))
out = []
done = False
for line in lines:
    out.append(line)
    if line.startswith("- **任务板执行（STATUS 52）**") and not done:
        out.append("- **任务板执行（STATUS 53）**：T12d mcqd（header-only，pyd 可用、mcqd(G) 正确）+ sirocco（VLA→std::vector 补丁，contpath 正确；contpath_mp 崩溃待修）+ rankwidth 无源码；另 libbraiding 1.3.2 构建成功（braiding.pyd 可导入）。")
        done = True
t = chr(10).join(out)
anchor = "- **源码获取（STATUS 52）**"
pit = ("- **sirocco（STATUS 53）**：上游代码用 VLA（GCC 扩展），MSVC 必须改成 std::vector；polynomial.hpp 里 9 处、sirocco.cpp 里 16 处，另 15 处 vector 传参要加 .data()；libsirocco 链接要带 mpfr.lib+gmp.lib。已知 contpath_mp heap corruption（0xC0000374），double 路径正常。" + chr(10)
       + "- **libbraiding/mcqd（STATUS 53）**：libbraiding 编译 braiding.cpp+cbraid.cpp 成 braiding.lib 并链接即可（braiding.pyd 可用）；mcqd 是 header-only，只需 mcqd.h 与 -I 前缀；upstream 镜像的 coxeter 目录名是 coxeter3。" + chr(10))
if anchor in t and "sirocco（STATUS 53）" not in t:
    t = t.replace(anchor, pit + anchor, 1)
    print("pitfalls added")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("HANDOFF updated, bullet:", done)
