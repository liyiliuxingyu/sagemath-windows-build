p = r"D:\sn\singular-port\HANDOFF.md"
lines = open(p, encoding="utf-8").read().split(chr(10))
out = []
done = False
for line in lines:
    out.append(line)
    if line.startswith("- **任务板执行（STATUS 72）**") and not done:
        out.append("- **任务板执行（STATUS 73）**：最终验证通过（FINAL_VERIFY.log：var/expand/factor/integral/matrix_det/GF/graph、maxima_lib、ecl_eval、ConPTY 均可用）；修复 maxima_lib 导入顺序（顶部 import sage.functions.other）后 from sage.all import * 恢复上游体验。新增 FINAL_REPORT.md 汇总 31/34、关键修复、剩余阻塞（T02/T03/T28）与环境路径。T20 PDF 驱动后台已建 7/111。")
        done = True
t = chr(10).join(out)
anchor = "- **T20 驱动（STATUS 72）**"
pit = "- **sage.all 导入（STATUS 73）**：maxima_lib 顶层需要在 import 时就能访问 sage.functions.other（否则 sage.calculus.all 在 all.py 里导入失败，var/integral 等不导出）；已在 maxima_lib.py 顶部加 import sage.functions.other。" + chr(10)
if anchor in t and "sage.all 导入（STATUS 73）" not in t:
    t = t.replace(anchor, pit + anchor, 1)
    print("pitfall added")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("HANDOFF updated, bullet:", done)
