p = r'D:\\sn\\singular-port\\STATUS.md'.replace(chr(92)*2, chr(92))
add = open(r'D:\\sn\\singular-port\\status62.md'.replace(chr(92)*2, chr(92)), encoding='utf-8').read()
t = open(p, encoding='utf-8').read()
if '## 62. Task-board execution: T18 doctest regression batch' in t:
    print('already present')
else:
    t = t.rstrip() + chr(10)*2 + add
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('appended section 62; lines:', t.count(chr(10)) + 1)
