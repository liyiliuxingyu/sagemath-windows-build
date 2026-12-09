p = r"D:\sn\singular-port\HANDOFF.md"
lines = open(p, encoding="utf-8").read().split(chr(10))
out = []
done = False
for line in lines:
    out.append(line)
    if line.startswith("- **任务板执行（STATUS 60）**") and not done:
        out.append("- **任务板执行（STATUS 61）**：T18 的 SageSpoofInOut 已加 Windows StringIO 捕获分支（不再 os.dup 控制台流），批量 doctest 不再瞬间整批崩溃（flatten 批量中仍全过、cachefunc 可跑 30s）；剩余 prandom.py NotImplementedError 与 cachefunc cython() 编译失败待修。")
        done = True
t = chr(10).join(out)
anchor = "- **doctest 输出捕获（STATUS 60）**"
pit = "- **SageSpoofInOut（STATUS 61）**：Windows 上用 os.dup2 捕获输出不可靠；forker.py 已改为 win32 分支使用 io.StringIO + sys.stdout/sys.stderr 保存/恢复，失败路径对已关闭流容错。" + chr(10)
if anchor in t and "SageSpoofInOut（STATUS 61）" not in t:
    t = t.replace(anchor, pit + anchor, 1)
    print("pitfall added")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("HANDOFF updated, bullet:", done)
