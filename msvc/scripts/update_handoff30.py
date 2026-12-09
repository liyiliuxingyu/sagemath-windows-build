p = r"D:\sn\singular-port\HANDOFF.md"
lines = open(p, encoding="utf-8").read().split(chr(10))
out = []
done = False
for line in lines:
    out.append(line)
    if line.startswith("- **任务板执行（STATUS 68）**") and not done:
        out.append("- **任务板执行（STATUS 69）**：**Maxima defsystem 构建完成**（MAXIMA_BUILD=0，Providing system maxima，181 个 .fasc）。关键修补：defsystem ECL 扩展改 fasc、do-compile-ecl 仅对 defmfun-check 预 load、删除失败编译的截断 fasc、ecl-port 去 c-inline+关 FPE trap、server 去 SIGPIPE、limit 的 #$ 字面量替换。下一步：MAXIMA_FAS 加载器 + MAXIMA_PREFIX 布局，接入 maxima_lib 验证。")
        done = True
t = chr(10).join(out)
anchor = "- **ECL 产物（STATUS 68）**"
pit = "- **Maxima 构建（STATUS 69）**：完整构建成功的修补要点：defsystem ECL 扩展用 fasc；do-compile-ecl 输出 fasc、只对 defmfun-check.lisp 预加载源码；失败编译会留下截断 .fasc 必须删掉重编；ecl-port 的 c-inline 需去掉且关 overflow trap；server.lisp 的 SIGPIPE 在 Windows 上禁用；limit.lisp 的 #$..$ 字面量换等价 Lisp 表达式。" + chr(10)
if anchor in t and "Maxima 构建（STATUS 69）" not in t:
    t = t.replace(anchor, pit + anchor, 1)
    print("pitfall added")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("HANDOFF updated, bullet:", done)
