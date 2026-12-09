p = r'D:\\sn\\singular-port\\HANDOFF.md'.replace(chr(92)*2, chr(92))
t = open(p, encoding='utf-8').read()

# 1) completed note after section 四 bullet about second batch
anchor = '- **第二批收尾（STATUS 40–41，2026-12-05）**'
i = t.find(anchor)
assert i > 0, 'anchor missing'
j = t.find(chr(10)*2, i)
add = (chr(10) + '- **任务板执行（STATUS 42）**：T06 sage_ostools 纯 Python 回退（sage/misc/sage_ostools.py）、T07 process 回退（sage/interfaces/process.py，PALP 已恢复上游 import）、T10 35 个未编译 Cython 模块分类（unbuilt_modules_classified.md）均已完成并验证。')
t = t[:j] + add + t[j:]

# 2) update section 五 item 2
old2 = '2. 可选：把 sage/all.py 逐步换回上游版本；sage.interfaces.process（POSIX-only Cython）未构建（PALP 已用本地 terminate 补丁绕过）；可继续补其他可选组件 stub。'
new2 = '2. 可选：把 sage/all.py 逐步换回上游版本；sage_ostools/process 已有纯 Python 回退（T06/T07），sagespawn 待 T08；可继续补其他可选组件 stub。'
if old2 in t:
    t = t.replace(old2, new2, 1)
    print('section 5 item 2 updated')
else:
    print('section 5 item 2 not found (check manually)')

# 3) pitfall about install plan / reconfigure
anchor3 = '- **第二批工具链经验（STATUS 40–41）**'
assert anchor3 in t, 'pitfall anchor missing'
pit = '- **meson-python editable 新增 .py 模块**：需加入目录 meson.build 的 install_sources 并运行 meson setup --reconfigure build/cp312 + meson compile（reconfigure 全量生成 1666 targets 约 5-8 分钟）；可编辑 finder 读 build/cp312/meson-info/intro-install_plan.json。若模块在 sage/all.py 的 stub 列表中，同时删除该 stub。' + chr(10)
t = t.replace(anchor3, pit + anchor3, 1)
open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
print('HANDOFF updated')
