p = r'D:\\sn\\singular-port\\HANDOFF.md'.replace(chr(92)*2, chr(92))
lines = open(p, encoding='utf-8').read().split(chr(10))
out = []
added = 0
for line in lines:
    out.append(line)
    if line.startswith('- **任务板执行（STATUS 44）**') and added == 0:
        out.append('- **任务板执行（STATUS 45）**：T27 sagemath_doc_html feature 打通（activate.d 增加 SAGE_DOC/SAGE_DOC_SRC，feature True）；T20 全量 PDF 文档后台启动（t20_pdf_all.py，分批可续跑，已建 1/111，受 4GB 内存/页面文件影响进度较慢）。')
        added += 1
t = chr(10).join(out)
open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
print('HANDOFF updated, added:', added)
print('SAGE_DOC mentions:', t.count('SAGE_DOC'))
