p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
bullet = "- **新目标轮1（STATUS 123）**：T86 完成——Givaro 4.2.0 核心库正式接入 Sage（src/meson.build Windows declare_dependency + msvc_prelude_sage.h + givaro.lib；finite_rings cpp_std=c++17；givintnumtheo.inl 三处 this-> 限定）。element_givaro/hom_finite_field_givaro 构建成功，GF(9,'a',implementation='givaro') 正常，4 个 givaro doctest 文件全过；finite_rings 回归 **ok 218→224**、test-fail 23→18；能力矩阵 139/114/25/0；最终 CI PASS。expected JSON 17 项（移除 4 个 givaro 文件）。新建后续任务 T87（剩余 2 个栈溢出）、T88（10 个 AV）、T89（GAP 编译包功能化）、T90（可搬移打包实测）。"
if "新目标轮1（STATUS 123" not in t:
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("HANDOFF updated")
else:
    print("already")
