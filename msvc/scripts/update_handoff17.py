p = r"D:\sn\singular-port\HANDOFF.md"
lines = open(p, encoding="utf-8").read().split(chr(10))
out = []
done = False
for line in lines:
    out.append(line)
    if line.startswith("- **任务板执行（STATUS 55）**") and not done:
        out.append("- **任务板执行（STATUS 56）**：T13 收尾——lcalc_Lfunction 移植成功（libLfunction MSVC 编译，-DPRECISION_DOUBLE + -D__restrict__=__restrict，lcalc.pyd 945KB，Dirichlet L 值计算正确）；linbox/fflas/givaro 结论：暂不移植；rankwidth 无源码；sirocco MPFR 路径仍崩溃（double 正常）。")
        done = True
t = chr(10).join(out)
anchor = "- **saGe -i（STATUS 55）**"
anchor = "- **sage -i（STATUS 55）**"
pit = "- **lcalc（STATUS 56）**：library 编译需要 -DPRECISION_DOUBLE；Cython 端（lcalc_sage.h 间接 include Lglobals.h/Lvalue.h）也需要同一宏，并且 MSVC 不认 __restrict__，要加 -D__restrict__=__restrict；头文件安装成 include/lcalc/*.h 才能满足 lcalc_sage.h 的 #include "lcalc/L.h"。" + chr(10)
if anchor in t and "lcalc（STATUS 56）" not in t:
    t = t.replace(anchor, pit + anchor, 1)
    print("pitfall added")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("HANDOFF updated, bullet:", done)
