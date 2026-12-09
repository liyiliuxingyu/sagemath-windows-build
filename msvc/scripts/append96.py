p = r'D:\\sn\\singular-port\\STATUS.md'
ad = open(r'D:\\sn\\singular-port\\status96.md', encoding='utf-8').read()
t = open(p, encoding='utf-8').read()
if '## 96. Task board T33+ round 2' in t:
    print('already present')
else:
    t = t.rstrip() + chr(10)*2 + ad
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('appended section 96; lines:', t.count(chr(10)) + 1)