p = r'D:\\sn\\singular-port\\HANDOFF.md'
t = open(p, encoding='utf-8').read()
if 'T33/T34/T35' not in t:
    bullet = '- **任务板执行（STATUS 95，goal轮1）**：T33 PARI/GP 与 T34 feature 枚举完成；T35 取得系统性进展：T18 misc 回归 cachefunc 64→1、lazy_attribute→0，修复 MSVC INCLUDE 环境要求、cython() stdout 静默、CachedFunction.__doc__ 换行、FileCache 分隔符、use_fork 无 fork 串行回退（precompute 可用）。剩余失败根因：matrix_cyclo_dense 导入失败（sage.modular，归 T40/T41）、PARI 错误类型差异、libSingular 多元因式分解（新 T48）。任务板 36/49，目标继续自动运行。'
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('bullet appended')
else:
    print('already')