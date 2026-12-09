p = r"D:\sn\singular-port\HANDOFF.md"
lines = open(p, encoding="utf-8").read().split(chr(10))
out = []
done = False
for line in lines:
    out.append(line)
    if line.startswith("- **任务板执行（STATUS 64）**") and not done:
        out.append("- **任务板执行（STATUS 65）**：T05 Maxima 进一步定位——defsystem 的 do-compile-ecl 已能成功编译首个文件（产出 .fasc, 4.5KB），但随后加载该产物失败（ECL 调试器控制台错误 GetNumberOfConsoleInputEvents）；下一步：绕过 mk:oos 逐文件 compile-file + 按序 load，或去掉 maxima.system 的 :compiler-options (:system-p t)，或修正 output 扩展名处理。")
        done = True
t = chr(10).join(out)
anchor = "- **GAP libgap（STATUS 64）**"
pit = "- **Maxima defsystem（STATUS 65）**：ECL 24 的 compile-file 在给出 .fas 输出名时会产出 .fasc（native compiled fasl，4.5KB），这种产物单独 load 会失败（需配套 .o/.c）；defsystem 的 :compiler-options (:system-p t) 是根因方向。" + chr(10)
if anchor in t and "Maxima defsystem（STATUS 65）" not in t:
    t = t.replace(anchor, pit + anchor, 1)
    print("pitfall added")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("HANDOFF updated, bullet:", done)
