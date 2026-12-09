p = r"D:\sn\singular-port\HANDOFF.md"
lines = open(p, encoding="utf-8").read().split(chr(10))
out = []
done = False
for line in lines:
    out.append(line)
    if line.startswith("- **任务板执行（STATUS 71）**") and not done:
        out.append("- **任务板执行（STATUS 72）**：T18 第三批（剩余 5 文件）完成——matrix0 944/30F、matrix_space 394/32F、element 402/14F、parent 257/4F，integer_mod_ring 单跑也 0xC0000005 崩溃（已记录）；累计 6229 tests/144 failures。T20 驱动修复（补 pdf 参数、PDF 文件名按标题搜索）后已真实构建（4/111+，约 4 分钟/本）。新增 BLOCKED_REPORT.md 记录 T02/T03/T28 根因（cygwin1.dll）与未来方案。")
        done = True
t = chr(10).join(out)
anchor = "- **能力矩阵（STATUS 71）**"
pit = "- **T20 驱动（STATUS 72）**：build_docs_batch.py 需要显式 "pdf" 参数；PDF 输出文件名是文档标题（如 ca/intro -> TutorialdeSage.pdf），检测已建产物要按目录递归找 *.pdf。integer_mod_ring.py 单跑 doctest 也会 0xC0000005 崩溃。" + chr(10)
if anchor in t and "T20 驱动（STATUS 72）" not in t:
    t = t.replace(anchor, pit + anchor, 1)
    print("pitfall added")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("HANDOFF updated, bullet:", done)
