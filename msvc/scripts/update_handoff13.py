p = r"D:\sn\singular-port\HANDOFF.md"
lines = open(p, encoding="utf-8").read().split(chr(10))
out = []
done = False
for line in lines:
    out.append(line)
    if line.startswith("- **任务板执行（STATUS 51）**") and not done:
        out.append("- **任务板执行（STATUS 52）**：T21 文档 plot 恢复（SAGE_DOCS_PLOTS=1 开关，需删 doctrees+html 才重生成；en/thematic_tutorials 生成 61 图，6 个 vector_calculus 示例失败已列清单）；T26 标准化 port.py（doctor/verify/build/clean/docs/pdf）+ PORT_BUILD.md + env_sage_dev.bat（绕过 mamba activate 在非交互 cmd 的失败）。")
        done = True
t = chr(10).join(out)
anchor = "- **GMP-ECM（STATUS 51）**"
pit = ("- **源码获取（STATUS 52）**：Sage 镜像 https://mirrors.mit.edu/sage/spkg/upstream/ 有各可选包目录（coxeter3、libbraiding、sirocco、mcqd、lcalc、ecm 等），GitHub 不可达时优先到这里取对应 tarball。" + chr(10)
       + "- **非交互 cmd 激活（STATUS 52）**：condabin\activate.bat 是 mamba hook，某些非交互 cmd 下会 ACTIVATE_EXIT=1 且 python 不在 PATH；改用 env_sage_dev.bat 直接设置 CONDA_PREFIX/PATH 并调用 activate.d 钩子。" + chr(10))
if anchor in t and "源码获取（STATUS 52）" not in t:
    t = t.replace(anchor, pit + anchor, 1)
    print("pitfalls added")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("HANDOFF updated, bullet:", done)
