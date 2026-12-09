p = r'D:\\sn\\singular-port\\HANDOFF.md'
t = open(p, encoding='utf-8').read()
if 'STATUS 97' not in t:
    bullet = '- **任务板执行（STATUS 97，goal轮3）**：T36 完成——Windows 版 GAP ExecuteProcess（CreateProcessA + 智能引用 + 路径反斜杠 + fd 映射）、GAP 库 Windows PATH 分号解析（files.gd）、doctest Windows fd 级输出捕获（forker.py dup2 临时文件）、libgap 导入时 eager init；element.pyx Exec doctest 去标签并通过（528 tests 全过），util/libgap/functional/sage_timeit 全过。T44 PDF 批次失败于 MiKTeX polyglossia language.dat.lua；已 initexmf --mklangs，下一轮用 SAGE_DOCBUILD_SKIP_SOURCES=1 重试。任务板 46/50。'
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('bullet appended')
else:
    print('already')