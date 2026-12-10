p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t20_pdf_all.py"
data = open(p, "rb").read()
print("size:", len(data))
print("has backspace:", b"\x08" in data)
idx = data.find(b"\x08")
print("idx:", idx, data[max(0,idx-80):idx+80])
# fix: replace "\x08uild" with "build"
if b"\x08uild" in data:
    data = data.replace(b"\x08uild", b"build")
    open(p, "wb").write(data)
    print("fixed backspace")
# show build_docs line
lines = open(p, encoding="utf-8").read().split(chr(10))
for i, line in enumerate(lines):
    if "build_docs_batch" in line:
        print(i, repr(line))
