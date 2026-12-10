p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t20_pdf_all.py"
t = open(p, encoding="utf-8").read()
bad = 'r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\\build_docs_batch.py"'
t2 = t.replace('r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\\build_docs_batch.py"', 'r"D:/sn/singular-port/build_docs_batch.py"')
# robust: replace the whole line containing build_docs_batch
lines = t2.split(chr(10))
for i, line in enumerate(lines):
    if "build_docs_batch.py" in line:
        lines[i] = '            [sys.executable, "-u", r"D:/sn/singular-port/build_docs_batch.py"] + chunk,'
t2 = chr(10).join(lines)
open(p, "w", encoding="utf-8", newline=chr(10)).write(t2)
print("T20 driver path fixed")
