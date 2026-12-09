p = r"D:\sn\singular-port\HANDOFF.md"
lines = open(p, encoding="utf-8").read().split(chr(10))
out = []
done = False
for line in lines:
    out.append(line)
    if line.startswith("- **任务板执行（STATUS 59）**") and not done:
        out.append("- **任务板执行（STATUS 60）**：T05 阻塞点定位（conda ECL 缺 c:build-fasl，Maxima 源码已准备，绕过方案已记录）；T18 首次批量 doctest 发现 forker SageSpoofInOut（os.dup2）在 Windows 上遇失败用例时抛 ValueError: I/O closed，单文件通过型正常（flatten 全过）；顺带修复 sage.env.cython_aliases Windows 兼容（缺库/ECL_CONFIG/os.uname）。")
        done = True
t = chr(10).join(out)
anchor = "- **ECL（STATUS 59）**"
pit = ("- **doctest 输出捕获（STATUS 60）**：Windows 上 SageSpoofInOut 基于 os.dup2，遇 doctest 失败路径会 ValueError: I/O operation on closed file，整批判为 framework error；需给 forker 加 StringIO 捕获的 Windows 分支。" + chr(10)
       + "- **cython_aliases（STATUS 60）**：sage.env.cython_aliases 在 Windows 需把缺失 pkgconfig 库当 optional、跳过不存在的 ECL_CONFIG、os.uname 用 sys.platform 兜底，否则 cython() 相关 doctest 直接崩。" + chr(10))
if anchor in t and "doctest 输出捕获（STATUS 60）" not in t:
    t = t.replace(anchor, pit + anchor, 1)
    print("pitfalls added")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("HANDOFF updated, bullet:", done)
