p = r'D:\\sn\\singular-port\\HANDOFF.md'
t = open(p, encoding='utf-8').read()
if 'STATUS 98' not in t:
    bullet = '- **任务板执行（STATUS 98，goal轮4，全部完成）**：T44 文档——修复 polyglossia/MiKTeX 与陈旧 aux，生成 25 本 book-level PDF（总数 26）、离线 MathJax 1401 本地/0 CDN、docbuild CLI 可用；T48 结论——libSingular/factory 多元高次因式分解缺陷（可约多项式静默返回输入，独立 Singular CLI 同多项式 >15min 未完成），记录为已知限制；T46 最终验证——port.py verify --quick/--full RC=0、GAP element/util/libgap doctest 全过、gp.py 全过（修 GP temp 路径 + PARI galdata/GP_DATA_DIR）；T47——pip 安装 lrcalc/cvxopt 使 feature present（103/34），其余 absent 分类记录。**任务板 50/50 全部完成**。'
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('HANDOFF updated')
else:
    print('already')