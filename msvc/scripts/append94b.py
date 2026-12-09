p = r'D:\\sn\\singular-port\\STATUS.md'
ad = open(r'D:\\sn\\singular-port\\status94b.md', encoding='utf-8').read()
t = open(p, encoding='utf-8').read()
if '### T35 progress (round 65, end)' in t:
    print('already present')
else:
    t = t.rstrip() + chr(10) + ad
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('appended T35 progress; lines:', t.count(chr(10)) + 1)