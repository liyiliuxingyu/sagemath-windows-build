import os, glob, re
pdfroot = r"D:\sn\sage-10.10\build\cp312\src\doc\pdf\en"
latexroot = r"D:\sn\sage-10.10\build\cp312\src\doc\latex\en"
print("=== PDFs ===")
tot = 0
for d in sorted(os.listdir(pdfroot)) if os.path.isdir(pdfroot) else []:
    p = os.path.join(pdfroot, d)
    pdfs = glob.glob(os.path.join(p, "**", "*.pdf"), recursive=True)
    for f in pdfs:
        sz = os.path.getsize(f)
        if sz > 1000:
            print(d, "|", os.path.basename(f), "|", sz, "bytes")
            tot += 1
print("pdf count:", tot)
print()
print("=== image embedding (sphinxincludegraphics occurrences in latex sources) ===")
for d in sorted(os.listdir(latexroot)) if os.path.isdir(latexroot) else []:
    tex = os.path.join(latexroot, d)
    if not os.path.isdir(tex): continue
    cnt = 0
    for f in glob.glob(os.path.join(tex, "*.tex")):
        t = open(f, encoding="utf-8", errors="replace").read()
        cnt += len(re.findall(r"sphinxincludegraphics", t))
    print(d, "->", cnt)
