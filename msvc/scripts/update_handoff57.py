p = r'D:\\sn\\singular-port\\HANDOFF.md'
t = open(p, encoding='utf-8').read()
if 'STATUS 96' not in t:
    bullet = '- **任务板执行（STATUS 96，goal轮2）**：T37 Cygwin 扫描（563 pyd、0 cygwin 依赖）、T38 gap.exe 生命周期（全场景 rc=0、pexpect quit/restart 正常）、T35 doctest 收尾（cachefunc/functional/lazy/rational/integer_ring/rational_field 全过；修复 cypari2 SystemError、NumPy2 int64 接口）、T40（padic_relaxed_element 编译成功；matrix 变体受 linbox 限制；cyclo 解耦 misc 使 sage.modular 可用）、T41/T42/T43（能力清单 139 features/100 present 重生成）、T45（CLI -pip/-sh/--package/--docbuild 实测通过）均已完成；T44 全量 PDF 后台构建已启动。任务板 45/50，剩 T36/T44/T46/T47/T48。'
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('bullet appended')
else:
    print('already')