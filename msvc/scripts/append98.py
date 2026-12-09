p = r'D:\\sn\\singular-port\\STATUS.md'
ad = open(r'D:\\sn\\singular-port\\status98.md', encoding='utf-8').read()
t = open(p, encoding='utf-8').read()
if '## 98. Round 4' in t:
    print('already present')
else:
    t = t.rstrip() + chr(10)*2 + ad
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('appended section 98; lines:', t.count(chr(10)) + 1)