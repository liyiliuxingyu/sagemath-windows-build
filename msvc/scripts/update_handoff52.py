p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
if "STATUS 91" not in t:
    t = t.rstrip() + chr(10) + "- **任务板执行（STATUS 91）**：pexpect GAP 接口打通（修 gap.py 的 -L 条件、重建 gap.exe）→ gap('1+1')=2 正常；GAP doctest 失败降至 3 个（element: Exec 子进程/GAP help pager；libgap: Givaro 有限域转换期望差异）+ permgroup_element 仅剩 gp(PARI) 失败（非 GAP）。util.pyx 全过。下一步配 pager 修 help、处理 Exec 与转换 doctest，随后可关 T03。详见 STATUS §91。" + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("bullet appended")
else:
    print("already")
