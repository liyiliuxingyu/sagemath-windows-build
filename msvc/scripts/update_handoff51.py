p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
if "STATUS 90" not in t:
    t = t.rstrip() + chr(10) + "- **任务板执行（STATUS 90）**：修复 GAP 文件/执行检查崩溃（shims access 的 X_OK 触发 MSVC invalid-parameter fastfail）→ 重编 shims+重链 libgap；sage -t util.pyx 全过（24 tests），element/libgap/permgroup_element doctest 不再崩溃、仅剩 3 类 pexpect GAP 接口 'Failed to start GAP' 失败；gap.py 已加 Windows 补丁（禁 workspace cache、-l native root）。原生 gap.exe 用 subprocess 可用，但 Sage ConPTY/WindowsSpawn 下 EOF，下一轮调试或加 optional feature 标记。详见 STATUS §90。" + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("bullet appended")
else:
    print("already")
