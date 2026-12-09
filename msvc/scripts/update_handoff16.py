p = r"D:\sn\singular-port\HANDOFF.md"
lines = open(p, encoding="utf-8").read().split(chr(10))
out = []
done = False
for line in lines:
    out.append(line)
    if line.startswith("- **任务板执行（STATUS 54）**") and not done:
        out.append("- **任务板执行（STATUS 55）**：T25 sage -i 实现（_run_install：纯数据包 pip 安装并登记到 D:\\sn\\winports\\installed_spkgs.json；编译型包友好报错）；验证 database_knotinfo 登记成功、gap 报友好错误、help 行更新。")
        done = True
t = chr(10).join(out)
anchor = "- **coxeter3 正确版本（STATUS 54）**"
pit = "- **sage -i（STATUS 55）**：仅纯数据包（database_knotinfo/database_matroids）支持自动 pip 安装并登记 registry；其余包报友好错误；新增包时把名字加进 _PURE_DATA_PACKAGES 即可。" + chr(10)
if anchor in t and "sage -i（STATUS 55）" not in t:
    t = t.replace(anchor, pit + anchor, 1)
    print("pitfall added")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("HANDOFF updated, bullet:", done)
