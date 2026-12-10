p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t20_pdf_all.py"
t = open(p, encoding="utf-8").read()
old = '[sys.executable, "-u", r"D:/sn/singular-port/build_docs_batch.py"] + chunk,'
new = '[sys.executable, "-u", r"D:/sn/singular-port/build_docs_batch.py", "pdf"] + chunk,'
if old in t:
    t = t.replace(old, new, 1)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("driver pdf arg fixed")
else:
    print("pattern not found / already")
