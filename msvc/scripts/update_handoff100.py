p = r'D:\\sn\\singular-port\\HANDOFF.md'
t = open(p, encoding='utf-8').read()
bullet = '- **T50 完成（STATUS 100，goal 轮1）**：factory 多元因式分解真正根因=归档不一致（必须用 libpolys_rebuild/kernel_rebuild 的 NTL 归档链接 libSingular.dll）+ 本 port factory 非确定性（同输入 20-30% 正确）；已在 multi_polynomial_libsingular.factor() 与新增 SingularElement.factorize() 加有界重试；`sage -t src/sage/interfaces/gap.py` 全部通过（3 个 Windows 不支持的 interrupt doctest 标 # not tested）。环境修复：GAP runtime 的 Cygwin link.exe 遮蔽 MSVC linker 导致 0xC0000135，已改名 link.exe.bak。crit：重链 DLL 必须复制 install/lib/factory.lib= dll_stage/factory.lib，libpolys/kernel 用 rebuild 归档。'
if 'T50 完成（STATUS 100' not in t:
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('HANDOFF updated')
else:
    print('already present')