p = r'D:\\sn\\singular-port\\STATUS.md'
ad = open(r'D:\\sn\\singular-port\\status97.md', encoding='utf-8').read()
t = open(p, encoding='utf-8').read()
if '## 97. T36 complete' in t:
    print('already present')
else:
    t = t.rstrip() + chr(10)*2 + ad
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('appended section 97; lines:', t.count(chr(10)) + 1)