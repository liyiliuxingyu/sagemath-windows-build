p = r'D:\\sn\\singular-port\\STATUS.md'
ad = open(r'D:\\sn\\singular-port\\status103b.md', encoding='utf-8').read()
t = open(p, encoding='utf-8').read()
if '### T51 batch-1 results' in t:
    print('already present')
else:
    t = t.rstrip() + ad
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('appended batch1 results')