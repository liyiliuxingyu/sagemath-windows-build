p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\STATUS.md"
ad = open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\status87.md", encoding="utf-8").read()
t = open(p, encoding="utf-8").read()
if "## 87. T02/T03 GAP integration works from Sage" in t:
    print("already present")
else:
    t = t.rstrip() + chr(10)*2 + ad
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("appended section 87; lines:", t.count(chr(10)) + 1)
