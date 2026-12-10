p = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\STATUS.md'
add = open(r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\status40.md', encoding='utf-8').read()
t = open(p, encoding='utf-8').read()
if '## 40. Offline toolchain and doctest batch' in t:
    print('already present')
else:
    t = t.rstrip() + chr(10)*2 + add
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('appended section 40; lines:', t.count(chr(10)) + 1)
