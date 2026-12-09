p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
if "STATUS 89" not in t:
    t = t.rstrip() + chr(10) + "- **任务板执行（STATUS 89）**：GAP 错误处理修复——去除 compat 头的 _setjmp/setjmp 覆盖，统一使用 MSVC CRT setjmp/_setjmp + longjmp，重编全部 trycatch 相关内核对象并重链 libgap.dll；Error()/1/0/多错误 eval 均正确抛 GAPError；sage -t src/sage/libs/gap/util.pyx 全部通过（24 tests）。剩余 T03：element.pyx doctest 0xC0000409 待定位；libgap.pyx/permgroup_element.pyx 剩余失败来自 pexpect GAP 接口（-L workspace/-l root），下一步 patch sage/interfaces/gap.py。回归 T02/T03 全过。" + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("bullet appended")
else:
    print("already")
