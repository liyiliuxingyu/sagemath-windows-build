p = r"D:\sn\singular-port\HANDOFF.md"
lines = open(p, encoding="utf-8").read().split(chr(10))
out = []
done47 = False
for line in lines:
    out.append(line)
    if line.startswith("- **任务板执行（STATUS 46）**") and not done47:
        out.append("- **任务板执行（STATUS 47）**：T29 Jupyter 打通（pip 装 jupyterlab 4.6.7/notebook 7.6.6，修补 kernel install 的 sys.executable/symlink，kernelspec sagemath 注册，sage -n jupyter 启动到 http://localhost:8888）；T20 PDF 工具链修复（sphinxcite 回退 + fontawesome7 pdfmapfile 注入 builders.py），en/faq 与 reference/spkg 端到端验证，全量 111 本受 4GB 内存限制改后台机会式构建。")
        done47 = True
t = chr(10).join(out)

old4 = "4. PDF 文档目前只构建了 en/faq；其余手册可用 build_docs_batch.py pdf <manual> 逐本构建。laTeX 索引由 makeindex 生成（无 xindy）。"
new4 = "4. PDF 文档：工具链已打通（sphinxcite/fontawesome7 修复），en/faq（main）与 reference/spkg（reference）端到端验证；全量 111 本在 4GB+harness 环境不可行（每本 10+ 分钟、大量换页），可用 t20_pdf_all.py（CHUNK=1，可续跑）在更大内存/空闲机器上继续；索引由 makeindex 生成（无 xindy）。"
if old4 in t:
    t = t.replace(old4, new4, 1)
    print("item 4 updated")

oldenv = "graph、pycosat、primecountpy、pplpy 0.9.0（自建）。"
newenv = "graph、pycosat、primecountpy、pplpy 0.9.0（自建）、jupyterlab 4.6.7/notebook 7.6.6/jupyter-server 2.21.1（pip 安装）。"
if oldenv in t:
    t = t.replace(oldenv, newenv, 1)
    print("env packages updated")

anchor_cmd = "    sage -b                                              :: 增量重建 Sage（run_fullbuild.bat）"
extra = (chr(10) + "    sage -n jupyter                                      :: 启动 Jupyter 服务器（需 jupyterlab/notebook）"
         + chr(10) + "    python D:\\sn\\singular-port\\build_docs_batch.py pdf reference/spkg   :: 参考手册 PDF 构建")
if anchor_cmd in t and "sage -n jupyter" not in t:
    t = t.replace(anchor_cmd, anchor_cmd + extra, 1)
    print("commands added")

anchor_pit = "- **editable finder 自动重建要禁用**"
pip = ("- **LaTeX PDF 修复（STATUS 47）**：Sphinx 生成的 citation 需要 sphinxcite（未加载 sphinxlatexindbibtoc）→ builders.py 在 win32 向 .tex 注入 providecommand/renewcommand 回退；MiKTeX 不自动激活 fontawesome7 字体 map → 注入 \\pdfmapfile{+fontawesome7.map}，并 initexmf --update-fndb/--mkmaps。\n"
       "- **Jupyter kernel（STATUS 47）**：sage/repl/ipython_kernel/install.py 在 win32 用 sys.executable 作为 kernel 命令、symlink 失败忽略；安装后 jupyter kernelspec list 应显示 sagemath。\n")
if anchor_pit in t and "LaTeX PDF 修复（STATUS 47）" not in t:
    t = t.replace(anchor_pit, pip + anchor_pit, 1)
    print("pitfalls added")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("HANDOFF updated")
