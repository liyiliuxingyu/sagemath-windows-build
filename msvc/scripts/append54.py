p = r'D:\\sn\\singular-port\\STATUS.md'.replace(chr(92)*2, chr(92))
add = open(r'D:\\sn\\singular-port\\status54.md'.replace(chr(92)*2, chr(92)), encoding='utf-8').read()
t = open(p, encoding='utf-8').read()
if '## 54. Coxeter3 upgraded to the exact Sage 10.10 version' in t:
    print('already present')
else:
    t = t.rstrip() + chr(10)*2 + add
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('appended section 54; lines:', t.count(chr(10)) + 1)
