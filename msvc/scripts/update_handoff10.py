p = r"D:\sn\singular-port\HANDOFF.md"
lines = open(p, encoding="utf-8").read().split(chr(10))
out = []
done = False
for line in lines:
    out.append(line)
    if line.startswith("- **任务板执行（STATUS 48）**") and not done:
        out.append("- **任务板执行（STATUS 49）**：T16/T17 Windows 独立 doctest runner（sage -t --windows-isolated，每文件独立子进程 + --isolated-timeout 强制超时；--isolated-jobs N 并发，实测 jobs=2 两文件均 PASS；默认 jobs=1 以适配 4GB 内存）。")
        done = True
t = chr(10).join(out)
anchor = "- **任务板执行（STATUS 49）**"
cmd = ("    sage -t --windows-isolated --isolated-timeout 600 --isolated-jobs 2 FILE1 FILE2   :: 每文件独立进程 doctest（超时/并发）" + chr(10))
if anchor in t and "sage -t --windows-isolated" not in t:
    t = t.replace(anchor, anchor + chr(10) + cmd.rstrip(), 1)
    print("command added")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("HANDOFF updated")
