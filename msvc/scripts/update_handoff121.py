p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
bullet = "- **轮5（STATUS 121）**：T73 完成（7 个 rc=3 文件定位到具体操作：CDF(-1,0).gamma()、DrinfeldModule 构造等，进程静默 exit 3，无 traceback，非 CRT abort；记录为 mpc/mpfr/PARI 栈残留缺陷）。T74 完成（900s 预算：matrix_cyclo_dense 900.2s、asymptotics 1045.4s、integer_mod 992.9s、fraction_field 961.9s 四个确认 timeout，其余同类）。T75 完成（matrix/args+constructor 修复通过，21 文件原因双语记录）。T79 运行中（9 本 EN 手册 SAGE_DOCS_PLOTS=1 PDF 构建）。任务板 **86/87**，仅剩 T79。"
if "轮5（STATUS 121" not in t:
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("HANDOFF updated")
else:
    print("already")
