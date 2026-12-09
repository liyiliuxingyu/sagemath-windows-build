p = r'D:\\sn\\singular-port\\STATUS.md'
ad = open(r'D:\\sn\\singular-port\\status92.md', encoding='utf-8').read()
t = open(p, encoding='utf-8').read()
if '## 92. T03 COMPLETE' in t:
    print('already present')
else:
    t = t.rstrip() + chr(10)*2 + ad
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('appended section 92; lines:', t.count(chr(10)) + 1)