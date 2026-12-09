p = r'D:\\sn\\sage-10.10\\src\\sage\\cli\\__init__.py'.replace(chr(92)*2, chr(92))
lines = open(p, encoding='utf-8').read().split(chr(10))
out = []
skip_next = 0
debug_markers = ('SAGE_CLI_DEBUG', 'cli_calls.log', '_f.write(', 'with open(r"D:')
for line in lines:
    if any(m in line for m in debug_markers):
        continue
    out.append(line)
t = chr(10).join(out)
old = '    try:' + chr(10) + '        return docmain.main()' + chr(10) + '    except SystemExit as exc:'
new = '    try:' + chr(10) + '        result = docmain.main()' + chr(10) + '        return 0 if result is None else int(result)' + chr(10) + '    except SystemExit as exc:'
if old in t:
    t = t.replace(old, new, 1)
    print('return fix applied')
else:
    print('return block pattern not found (check current text)')
open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
print('debug lines removed; remaining SAGE_CLI_DEBUG refs:', t.count('SAGE_CLI_DEBUG'))
