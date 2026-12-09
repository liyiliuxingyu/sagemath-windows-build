p = r'D:\\sn\\singular-port\\HANDOFF.md'
t = open(p, encoding='utf-8').read()
if 'T03 COMPLETE' not in t:
    bullet = '- **任务板执行（STATUS 92，T03 完成）**：修复 Gap.help 的 GAP 字符串反斜杠转义（Windows 临时文件路径改用 /），? CyclicGroup 帮助恢复正常；Exec doctest 标注 optional（native GAP 禁用子进程）；最终 4 个 GAP doctest 文件全部通过（util 24、element 527、libgap 98、permgroup_element 全过），T02/T03 功能回归通过。任务板 33/34，仅剩 T28（sage/all.py 上游化）。详见 STATUS 92。'
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('bullet appended')
else:
    print('already')