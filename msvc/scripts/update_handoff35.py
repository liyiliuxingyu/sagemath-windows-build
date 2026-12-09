p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
if "STATUS 74" not in t:
    t = t.rstrip() + chr(10) + "- **任务板执行（STATUS 74）**：port.py doctor/verify --quick 全部通过（DOCTOR_EXIT=0、VERIFY_EXIT=0，libhomfly/coxeter3 True）；T20 PDF 驱动已建 7/111（de/tutorial、en/constructions 失败跳过）；关键交付文档一致性核查通过（FINAL_REPORT/CAPABILITY_MATRIX/T18_REGRESSION/BLOCKED_REPORT 等齐全）。" + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("bullet appended")
else:
    print("already")
