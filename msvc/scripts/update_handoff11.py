p = r"D:\sn\singular-port\HANDOFF.md"
lines = open(p, encoding="utf-8").read().split(chr(10))
out = []
done = False
for line in lines:
    out.append(line)
    if line.startswith("- **任务板执行（STATUS 49）**") and not done:
        out.append("- **任务板执行（STATUS 50）**：T12a coxeter3 移植完成（mirror 的 coxeter3-1.1.spkg，MSVC 构建 coxeter3.lib；修复 files.h 重复默认参数、not/and/or 宏；decl.pxd 命名空间适配 1.1；feature True、CoxGroup(['A',5]).order()=720、高层 CoxeterGroup(implementation='coxeter3') 构造成功）。")
        done = True
t = chr(10).join(out)
anchor = "- **libhomfly（STATUS 48）**"
pit = "- **coxeter3（STATUS 50）**：mirror 只有 coxeter3-1.1（Sage 10.10 期望更新 fork）；1.1 头文件命名空间是 coxgroup/type，需改 decl.pxd 的 coxeter:: 前缀；MSVC 不认 not/and/or 关键字，用 /FI msvc_compat_coxeter.h 宏；files.h 有重复默认参数需删一处。" + chr(10)
if anchor in t and "coxeter3（STATUS 50）" not in t:
    t = t.replace(anchor, pit + anchor, 1)
    print("pitfall added")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("HANDOFF updated, bullet:", done)
