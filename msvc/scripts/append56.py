p = r'D:\\sn\\singular-port\\STATUS.md'.replace(chr(92)*2, chr(92))
add = open(r'D:\\sn\\singular-port\\status56.md'.replace(chr(92)*2, chr(92)), encoding='utf-8').read()
t = open(p, encoding='utf-8').read()
if '## 56. Task-board execution: T13 lcalc port and optional-lib conclusions' in t:
    print('already present')
else:
    t = t.rstrip() + chr(10)*2 + add
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('appended section 56; lines:', t.count(chr(10)) + 1)
