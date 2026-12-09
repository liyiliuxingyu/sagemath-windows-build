p = r'D:\\sn\\singular-port\\HANDOFF.md'.replace(chr(92)*2, chr(92))
t = open(p, encoding='utf-8').read()

# 1) update section 5 item about data location
old7 = '7. 已装 4d polytopes 数据约 10.8GB 在 <env>\\\\share\\\\reflexive_polytopes\\\\Hodge4d，注意磁盘占用。'
new7 = '7. 4d polytopes 数据（约 11GB）已外置到 D:\\\\sn\\\\winports\\\\sage-data\\\\reflexive_polytopes，由 activate.d 的 POLYTOPE_DATA_DIR 指向（env 不再占用）。'
if old7 in t:
    t = t.replace(old7, new7, 1)
    print('section 5 item 7 updated')
else:
    print('section 5 item 7 not found; searching...')
    i = t.find('4d polytopes 数据')
    print('context:', t[i-40:i+160] if i > 0 else 'not found')

# 2) completed bullet after T06/T07/T10 note
anchor = '- **任务板执行（STATUS 42）**'
i = t.find(anchor)
assert i > 0, 'task-board anchor missing'
j = t.find(chr(10)*2, i)
add = chr(10) + '- **任务板执行（STATUS 43）**：T22 离线 MathJax 集成到 build_docs_batch.py（增量 localize_mathjax，实测 0 CDN）、T30 BATCH_STRATEGY.md（4GB 内存建筑/文档/doctest 策略）、T31 4d polytopes 数据外置到 D:\\\\sn\\\\winports\\\\sage-data 并验证 feature/PALP 均正常。'
t = t[:j] + add + t[j:]

# 3) pitfall note
anchor2 = '- **第二批工具链经验（STATUS 40–41）**'
pit = '- **文档 MathJax 自动离线化**：build_docs_batch.py 已内置 localize_mathjax()（按 mtime 增量重写新页面，能用 SAGE_DOCS_OFFLINE_MATHJAX=0 关闭）；手动全量处理用 offline_mathjax.py。数据目录类似：POLYTOPE_DATA_DIR 指向 D:\\\\sn\\\\winports\\\\sage-data\\\\reflexive_polytopes（activate.d），不要放回 env\\share。' + chr(10)
if anchor2 in t:
    t = t.replace(anchor2, pit + anchor2, 1)
    print('pitfall added')
else:
    print('pitfall anchor missing')
open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
print('HANDOFF updated')
