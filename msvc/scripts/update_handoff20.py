p = r"D:\sn\singular-port\HANDOFF.md"
lines = open(p, encoding="utf-8").read().split(chr(10))
out = []
done = False
for line in lines:
    out.append(line)
    if line.startswith("- **任务板执行（STATUS 58）**") and not done:
        out.append("- **任务板执行（STATUS 59）**：T04 以“清晰报错”分支完成（solve/simplify/limit 抛 NotImplementedError；Maxima Windows 二进制不可得）；T05 取得实质进展——ECL 26.5.5（conda 包解包）编译 sage.libs.ecl 成功，ecl_eval('(+ 1 2)')=3；maxima_lib 仍待 Maxima Lisp 源加载。")
        done = True
t = chr(10).join(out)
anchor = "- **sagespawn（STATUS 58）**"
pit = ("- **ECL（STATUS 59）**：conda-forge 的 ecl 26.5.5 正好匹配 Sage 要求；Windows 构建需 /FI ecl_win_compat.h 提供 struct sigaction/sigaction_t/SIGBUS 桩；Python 3.8+ 扩展模块不搜索 PATH，ecl.dll 与 libgmp-10.dll 必须复制到 <env>\\Library\\bin（与 homfly/gc 相同做法）。" + chr(10))
if anchor in t and "ECL（STATUS 59）" not in t:
    t = t.replace(anchor, pit + anchor, 1)
    print("pitfall added")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("HANDOFF updated, bullet:", done)
