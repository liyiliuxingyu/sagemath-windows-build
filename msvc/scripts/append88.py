p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\STATUS.md"
ad = open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\status88.md", encoding="utf-8").read()
t = open(p, encoding="utf-8").read()
if "## 88. GAP error-handling crash narrowed" in t:
    print("already present")
else:
    t = t.rstrip() + chr(10)*2 + ad
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("appended section 88; lines:", t.count(chr(10)) + 1)
