p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t20_pdf_all.py"
lines = open(p, encoding="utf-8", errors="replace").read().split(chr(10))
changed = False
for i, line in enumerate(lines):
    if "build_docs_batch" in line:
        print(i, repr(line))
        lines[i] = '            [sys.executable, "-u", r"D:/sn/singular-port/build_docs_batch.py"] + chunk,'
        changed = True
if changed:
    open(p, "w", encoding="utf-8", newline=chr(10)).write(chr(10).join(lines))
    print("fixed")
