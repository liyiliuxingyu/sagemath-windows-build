p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\runtime\opt\gap-4.16.1\lib\type.g"
t = open(p, encoding="utf-8", errors="replace").read()
bs = chr(92)
bad = '    Print("#NR-start' + bs + 'n");' + chr(10) + '    local   rep, filt;'
good = '    local   rep, filt;' + chr(10) + '    Print("#NR-start' + bs + 'n");'
if bad in t:
    t = t.replace(bad, good)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("fixed local ordering")
else:
    print("pattern not found")
