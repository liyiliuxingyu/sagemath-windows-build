p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\gap_link_exe.bat"
t = open(p, encoding="latin-1").read()
if "/MAPINFO:LINES" not in t:
    t = t.replace('/MAP:"%W%\\gap.map"', '/MAP:"%W%\\gap.map" /MAPINFO:LINES')
    open(p, "w", encoding="latin-1", newline=chr(13)+chr(10)).write(t)
    print("MAPINFO added")
else:
    print("already")
