p = r'D:\\sn\\singular-port\\STATUS.md'
ad = open(r'D:\\sn\\singular-port\\status98b.md', encoding='utf-8').read()
t = open(p, encoding='utf-8').read()
if 'Round-4 closing numbers' in t:
    print('already present')
else:
    t = t.rstrip() + chr(10) + ad
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('appended closing numbers')