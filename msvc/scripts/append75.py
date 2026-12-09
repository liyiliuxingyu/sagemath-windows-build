p = r'D:\\sn\\singular-port\\STATUS.md'.replace(chr(92)*2, chr(92))
ad = open(r'D:\\sn\\singular-port\\status75.md'.replace(chr(92)*2, chr(92)), encoding='utf-8').read()
t = open(p, encoding='utf-8').read()
if '## 75. LaTeX box-drawing sanitizer' in t:
    print('already present')
else:
    t = t.rstrip() + chr(10)*2 + ad
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('appended section 75; lines:', t.count(chr(10)) + 1)
