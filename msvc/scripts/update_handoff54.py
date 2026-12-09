p = r'D:\\sn\\singular-port\\HANDOFF.md'
t = open(p, encoding='utf-8').read()
if 'T28 COMPLETE' not in t:
    bullet = '- **任务板执行（STATUS 93，全部完成）**：T28 上游化完成——从 all_original.py.bak 恢复上游 Sage 10.10 的 sage/all.py（curated 版本备份为 all_curated.py.bak），无需 Windows 补丁即导入成功：from sage.all import * OK、port.py verify --quick 通过（Sage 10.10/libhomfly/coxeter3）、sage -c 冒烟通过、sage -t src/sage/all.py 全部通过（15 tests）。任务板 34/34 全部完成。'
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('bullet appended')
else:
    print('already')