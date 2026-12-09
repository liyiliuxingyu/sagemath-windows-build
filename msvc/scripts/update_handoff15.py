p = r"D:\sn\singular-port\HANDOFF.md"
lines = open(p, encoding="utf-8").read().split(chr(10))
out = []
done = False
for line in lines:
    out.append(line)
    if line.startswith("- **任务板执行（STATUS 53）**") and not done:
        out.append("- **任务板执行（STATUS 54）**：coxeter3 升级为 Sage 10.10 官方版本 coxeter-8ac9c（镜像 upstream/coxeter3/），decl.pxd 还原 upstream（coxeter::），MSVC 重编 coxeter3.lib 4.3MB，模块 407KB，feature/API/高层 CoxeterGroup 验证通过。")
        done = True
t = chr(10).join(out)
anchor = "- **sirocco（STATUS 53）**"
pit = "- **coxeter3 正确版本（STATUS 54）**：官方版本源码自带 namespace coxeter，可直接用 upstream decl.pxd；sage.cpp/sage.h 从 build/pkgs/coxeter3/patches/sage.patch 提取，files.h 需删重复 printHeckeElt，directories.h 改绝对路径；镜像目录名是 coxeter3。" + chr(10)
if anchor in t and "coxeter3 正确版本（STATUS 54）" not in t:
    t = t.replace(anchor, pit + anchor, 1)
    print("pitfall added")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("HANDOFF updated, bullet:", done)
