p = r'D:\\sn\\singular-port\\HANDOFF.md'
t = open(p, encoding='utf-8').read()
bullet = '- **轮4（STATUS 104/105，goal 完成）**：T51 完成——可续跑 doctest 基线（批次1 src/sage/misc 85/102 ok、批次2 src/sage/structure 完成；累计 142 runs/120 ok/22 fail，失败均为 Windows/POSIX 兼容、可选工具或预先存在归一化差异），补丁驱动超时（Popen+taskkill /T）。能力矩阵修复 gap feature GAPError 与 sage.symbolic lazy 属性问题后 **139 features / present 105 / absent 34 / errors 0**，CAPABILITY_MATRIX.md 已更新。残余任务板 T49–T57 **59/59 全部完成**；最终入口：ENVIRONMENT.md、run_verify.bat、patch_editable_loader.py（勿丢）。'
if '轮4（STATUS 104/105' not in t:
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('HANDOFF updated')
else:
    print('already present')