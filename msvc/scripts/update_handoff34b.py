p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
if "STATUS 73" not in t:
    t = t.rstrip() + chr(10) + "- **任务板执行（STATUS 73）**：最终验证通过（FINAL_VERIFY.log：var/expand/factor/integral/matrix_det/GF/graph、maxima_lib、ecl_eval、ConPTY 均可用）；修复 maxima_lib 导入顺序后 from sage.all import * 恢复上游体验。新增 FINAL_REPORT.md 汇总 31/34 完成、关键修复、剩余阻塞（T02/T03/T28）与环境路径。T20 PDF 驱动后台已建 7/111。" + chr(10)
    if "sage.all 导入（STATUS 73）" not in t:
        t += "- **sage.all 导入（STATUS 73）**：maxima_lib 顶层需在 import 时 доступ sage.functions.other（否则 sage.calculus.all 在 all.py 里导入失败，var/integral 不导出）；已加 import sage.functions.other。" + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("bullet appended")
else:
    print("already contains STATUS 73")
