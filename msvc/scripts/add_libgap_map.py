p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\gap_link_attempt3.bat"
t = open(p, encoding="latin-1").read()
if "/MAP:" not in t:
    t = t.replace('/IMPLIB:"%W%\\libgap.lib"', '/IMPLIB:"%W%\\libgap.lib" /MAP:"%W%\\libgap.map"')
    open(p, "w", encoding="latin-1", newline=chr(13)+chr(10)).write(t)
    print("libgap map added")
else:
    print("already")
