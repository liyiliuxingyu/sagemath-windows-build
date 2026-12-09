p = r"D:\sn\singular-port\HANDOFF.md"
lines = open(p, encoding="utf-8").read().split(chr(10))
out = []
done = False
for line in lines:
    out.append(line)
    if line.startswith("- **任务板执行（STATUS 69）**") and not done:
        out.append("- **任务板执行（STATUS 70）**：**T05 完成**——Maxima 5.49.0 用 conda ECL 构建（181 .fasc，STATUS 69）并打通运行时：maxima_loader.lisp 作 MAXIMA_FAS（load defsystem+maxima、provide maxima、set-readtable-for-macsyma、占位 sb-bsd-sockets 包），activate.d 设 MAXIMA_PREFIX/MAXIMA_FAS/MAXIMA_USERDIR/MAXIMA_LAYOUT_AUTOTOOLS=false，maxima_lib.py 加 win32 readtable 补丁；证据 maxima(1+1)=2、factor(x^2-1)=(x-1)(x+1)，MAXIMA_T05_OK。")
        done = True
t = chr(10).join(out)
anchor = "- **Maxima 构建（STATUS 69）**"
pit = "- **maxima_lib（STATUS 70）**：MAXIMA_FAS 指向 maxima_loader.lisp；需在 activate.d 设 MAXIMA_PREFIX（Maxima 源码树）、MAXIMA_USERDIR、MAXIMA_LAYOUT_AUTOTOOLS=false；loader 要 (set-readtable-for-macsyma) 并且 maxima_lib.py 也要补这一句（load 内部的 setq *readtable* 会被 load 绑定丢弃）；server.lisp 的 sb-bsd-sockets require 需占位包。" + chr(10)
if anchor in t and "maxima_lib（STATUS 70）" not in t:
    t = t.replace(anchor, pit + anchor, 1)
    print("pitfall added")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("HANDOFF updated, bullet:", done)
