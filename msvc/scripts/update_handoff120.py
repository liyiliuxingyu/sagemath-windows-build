p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
bullet = "- **轮4（STATUS 120）**：T74 超时分诊进行中——matrix_cyclo_dense **900.2s 超时**、asymptotics **1045.4s 超时**，其余 5 文件运行中（900s 预算），属真实耗时/hang 而非快速崩溃。T75 报告完成（T75_DOCTEST_DIFFERENCES EN+zh 入索引）：修 matrix/args（numpy2 repr 省略号）与 matrix/constructor（LLP64 OverflowError 期望）；21 个残留文件原因逐条记录。T79 脚本就绪（9 本 EN 手册 SAGE_DOCS_PLOTS=1，T74 结束后运行）。T73：rc=3 文件日志无输出无汇总，子进程在导入/初始化阶段中止，待串行单跑抓 traceback。"
if "轮4（STATUS 120" not in t:
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("HANDOFF updated")
else:
    print("already")
