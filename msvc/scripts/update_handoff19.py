p = r"D:\sn\singular-port\HANDOFF.md"
lines = open(p, encoding="utf-8").read().split(chr(10))
out = []
done = False
for line in lines:
    out.append(line)
    if line.startswith("- **任务板执行（STATUS 57）**") and not done:
        out.append("- **任务板执行（STATUS 58）**：T08 sagespawn 兼容实现——新增纯 Python src/sage/interfaces/sagespawn.py（Windows 专用安装），SageSpawn 基于 pexpect PopenSpawn 管道，支持 expect/sendline/terminate/close；验证 expect('42') 匹配、repr/close 正常。ConPTY（T09）未实现，语义降级已记录。")
        done = True
t = chr(10).join(out)
anchor = "- **jmol/imagemagick（STATUS 57）**"
pit = "- **sagespawn（STATUS 58）**：Windows 上 sagespawn.pyx（POSIX pty）不构建，需纯 Python 回退 sagespawn.py（仅 is_windows 安装；POSIX 上 .so 优先）；SageSpawn 用 pexpect PopenSpawn 管道，无回显/行缓冲语义。" + chr(10)
if anchor in t and "sagespawn（STATUS 58）" not in t:
    t = t.replace(anchor, pit + anchor, 1)
    print("pitfall added")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("HANDOFF updated, bullet:", done)
