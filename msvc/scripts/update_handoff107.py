p = r'D:\\sn\\singular-port\\HANDOFF.md'
t = open(p, encoding='utf-8').read()
bullet = '- **P0 收尾（STATUS 107，goal 轮1）**：T58——新增 `doctest_baseline_expected.json`（22 个已知 Windows/POSIX/可选工具/上游差异失败，逐条原因），基线驱动标记 expected 并重生成 T18_REGRESSION_auto.md（当前 152 runs/128 ok/22 expected/2 fail；2 个新失败属 batch3，转 T59 分类）；T61——check_final 新增 EXPECTED 列表（interfaces_maxima），**串行运行 31/31 通过、expected=1、127.6s、RC=0**（并发 doctest 会超时，验证须串行）。batch3（src/sage/rings 372 文件）重启后台续跑。双语文档 README/USAGE/LIMITATIONS 已补充 expected 机制。'
if 'P0 收尾（STATUS 107' not in t:
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('HANDOFF updated')
else:
    print('already present')