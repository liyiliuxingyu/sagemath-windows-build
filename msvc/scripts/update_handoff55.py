p = r'D:\\sn\\singular-port\\HANDOFF.md'
t = open(p, encoding='utf-8').read()
if 'T33/T34' not in t:
    bullet = '- **任务板执行（STATUS 94，轮65）**：T33 PARI/GP 接口修复（pari-gcc 隔离目录 + ConPTYSpawn）→ gp() 可用、sage -t gp.py 全过；T34 sage.features 枚举修复（editable loader 回退 SAGE_SRC）→ all_features()=139、feature_inventory present 100/missing 36；T35 定位并修复 feature 检测恢复后的 permgroup 崩溃（GAP 64m workspace 太小 → env.py 默认 SAGE_GAP_MEMORY=256m），permgroup_element 与 libgap/util/element doctest 全过；剩余 gap.py 9 failures 源自 Singular 转换差异。任务板 T33/T34 complete，T35 in progress。'
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('bullet appended')
else:
    print('already')