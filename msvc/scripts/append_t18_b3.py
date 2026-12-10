p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\T18_REGRESSION.md"
t = open(p, encoding="utf-8").read()
add = open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t18_batch3_add.md", encoding="utf-8").read()
if "Batch 3 - the remaining five core files" not in t:
    t = t.rstrip() + add
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("T18_REGRESSION updated")
else:
    print("already")
