p = r"D:\sn\singular-port\HANDOFF.md"
lines = open(p, encoding="utf-8").read().split(chr(10))
out = []
done = False
for line in lines:
    out.append(line)
    if line.startswith("- **任务板执行（STATUS 67）**") and not done:
        out.append("- **任务板执行（STATUS 68）**：Maxima/ECL 构建突破——ECL 默认 compile-file 产物是 .fasc 且可 load（显式 .fas 不行）；defsystem ECL 扩展改 fasc、maxima.system do-compile-ecl 输出 .fasc 并在编译前 load 源文件；defsystem 已成功编译并加载 24 个 Maxima 文件（maxima-package 等），当前卡在 src/mforma.lisp 的 LET 重复绑定 MAXIMA::|:-FLAG| 宏展开问题。T20 PDF 驱动已用修好的跳过逻辑重启。")
        done = True
t = chr(10).join(out)
anchor = "- **GAP 运行时（STATUS 67）**"
pit = "- **ECL 产物（STATUS 68）**：conda ECL 的 compile-file 默认产物是 .fasc（可 load）；显式给 .fas 输出名时 load 会失败（Error: 操作成功完成）。做 Maxima 构建时：defsystem 的 ECL 扩展要改 fasc，且在 compile-file 前先 (load file) 让同文件宏的辅助函数在编译期可用。" + chr(10) + "- **Maxima mforma（STATUS 68）**：编译 mforma.lisp 报 LET: The variable MAXIMA::|:-FLAG| occurs more than once（宏展开重复绑定），疑似 ECL 24.5 与 Maxima 5.49 兼容问题；后续需针对该文件/宏处理。" + chr(10)
if anchor in t and "ECL 产物（STATUS 68）" not in t:
    t = t.replace(anchor, pit + anchor, 1)
    print("pitfalls added")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("HANDOFF updated, bullet:", done)
