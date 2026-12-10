p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\gap_link_exe.bat"
t = open(p, encoding="latin-1").read()
if "/STACK:" not in t:
    t = t.replace('/link /SUBSYSTEM:CONSOLE', '/link /SUBSYSTEM:CONSOLE /STACK:67108864')
    open(p, "w", encoding="latin-1", newline=chr(13)+chr(10)).write(t)
    print("stack size added")
else:
    print("already")
