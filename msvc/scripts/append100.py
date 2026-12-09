p = r'D:\\sn\\singular-port\\STATUS.md'
ad = open(r'D:\\sn\\singular-port\\status100.md', encoding='utf-8').read()
t = open(p, encoding='utf-8').read()
if '## 100. T50 fixed' in t:
    print('already present')
else:
    t = t.rstrip() + chr(10)*2 + ad
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('appended section 100')