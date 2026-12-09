p = r'D:\\sn\\singular-port\\HANDOFF.md'.replace(chr(92)*2, chr(92))
lines = open(p, encoding='utf-8').read().split(chr(10))
out = []
added = 0
for line in lines:
    out.append(line)
    if line.startswith('- **任务板执行（STATUS 43）**') and added == 0:
        out.append('- **任务板执行（STATUS 44）**：T23 sage CLI 补齐 POSIX 包装命令（-t/--docbuild/-sh/-b/-pip/-i/--upgrade/--package，懒加载保证快速启动）；T24 sage --docbuild 接入并修复 docmain.main() 返回 None 导致 argparse 误报的 bug（实测 en/faq html exit 0）。')
        added += 1
t = chr(10).join(out)

old = '    cmd /c D:\\\\sn\\\\singular-port\\\\run_final_verify.bat     :: 全量功能验证，期望 ALL CHECKS PASSED'
new = (old + chr(10)
       + '    sage --help                                          :: 包装命令（-t/--docbuild/-sh/-b/-pip/...）' + chr(10)
       + '    sage --docbuild en/faq html                           :: 构建单本 HTML 文档' + chr(10)
       + '    sage -b                                              :: 增量重建 Sage')
if old in t:
    t = t.replace(old, new, 1)
    print('commands section updated')
else:
    print('commands marker not found; will still write bullet')
open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
print('HANDOFF updated; added bullet =', added)
