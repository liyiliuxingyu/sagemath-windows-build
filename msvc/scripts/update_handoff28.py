p = r"D:\sn\singular-port\HANDOFF.md"
lines = open(p, encoding="utf-8").read().split(chr(10))
out = []
done = False
for line in lines:
    out.append(line)
    if line.startswith("- **任务板执行（STATUS 66）**") and not done:
        out.append("- **任务板执行（STATUS 67）**：T20 PDF 驱动修复（失败文档记录并跳过、修 backspace 路径 bug、重启）；T02 GAP 运行时根因确认（libgap 调用在 GAP_Initialize C 层无限自旋、sage.all 因加载 gap pyd 崩溃），已把本轮构建的 gap .pyd 移出到 D:\sn\winports\gap_built_pyd 备份，sage.all 恢复（约 240s）；T02 仍 open（需 gap.exe 子进程或 MSVC libgap）。")
        done = True
t = chr(10).join(out)
anchor = "- **ECL fasl（STATUS 66）**"
pit = "- **GAP 运行时（STATUS 67）**：官方 GAP 4.16.1 Windows 是 MSYS2/Cygwin 构建，libgap.dll 在原生 Python 进程内 GAP_Initialize 会无限自旋/崩溃；gap 相关 .pyd 已备份移出 build 目录（D:\sn\winports\gap_built_pyd），避免 sage.all 崩溃。" + chr(10) + "- **T20 PDF 驱动（STATUS 67）**：驱动循环必须记录失败集合并跳过失败文档，否则同一个崩溃文档（ca/intro, 0xC0000005）会阻塞整个队列；补丁时注意 Windows 路径中的 \b 会被 python 字符串转义为退格。" + chr(10)
if anchor in t and "GAP 运行时（STATUS 67）" not in t:
    t = t.replace(anchor, pit + anchor, 1)
    print("pitfalls added")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("HANDOFF updated, bullet:", done)
