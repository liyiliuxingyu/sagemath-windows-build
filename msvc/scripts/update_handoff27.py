p = r"D:\sn\singular-port\HANDOFF.md"
lines = open(p, encoding="utf-8").read().split(chr(10))
out = []
done = False
for line in lines:
    out.append(line)
    if line.startswith("- **任务板执行（STATUS 65）**") and not done:
        out.append("- **任务板执行（STATUS 66）**：T09 ConPTY 完成——pip 安装 pywinpty，sagespawn.py 增加 conpty_available()/WindowsConPTYSpawn（pty 风格 send/sendline/read/isalive/wait/close），cmd.exe 交互 echo 验证成功（CONPTY_SPAWN_OK）；T05 根因确认：conda ECL 无法加载任何编译 fasl（最小 hello 实验也报 LOAD 失败，error code 0），需源码重建 ECL 或改用 SBCL 做 maxima 可执行文件。")
        done = True
t = chr(10).join(out)
anchor = "- **Maxima defsystem（STATUS 65）**"
pit = "- **ECL fasl（STATUS 66）**：conda 的 ECL 编译 hello 后 load 也失败（Error: 操作成功完成），即该 ECL 构建的 fas 加载器损坏；Maxima 构建在此 ECL 上不可行，需源码重建 ECL（自带 msvc 文件）或用 SBCL 构建 maxima 可执行文件。" + chr(10) + "- **ConPTY（STATUS 66）**：T09 用 pywinpty（pip 安装）作为 ConPTY 后端，WindowsConPTYSpawn 提供 pty 语义；SageSpawn 默认仍是 pexpect/PopenSpawn 以保持兼容。" + chr(10)
if anchor in t and "ECL fasl（STATUS 66）" not in t:
    t = t.replace(anchor, pit + anchor, 1)
    print("pitfalls added")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("HANDOFF updated, bullet:", done)
