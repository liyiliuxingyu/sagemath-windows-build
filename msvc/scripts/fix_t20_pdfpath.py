p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t20_pdf_all.py"
t = open(p, encoding="utf-8").read()
# replace pdf_path function
start = t.find("def pdf_path(doc):")
end = t.find("def log(msg):")
new_func = '''def pdf_paths(doc):
    """Return the list of PDF files built for a manual.

    Output PDF filenames are document titles (e.g. ca/intro ->
    TutorialdeSage.pdf), so look for any *.pdf below the manual's directory.
    """
    d = os.path.join(PDFDIR, doc)
    if not os.path.isdir(d):
        return []
    found = []
    for root, _dirs, files in os.walk(d):
        for f in files:
            if f.endswith(".pdf"):
                found.append(os.path.join(root, f))
    return found


def has_pdf(doc):
    return bool(pdf_paths(doc))


def pdf_path(doc):
    found = pdf_paths(doc)
    return found[0] if found else os.path.join(PDFDIR, doc, "MISSING.pdf")


'''
if "def has_pdf(doc):" not in t:
    t = t[:start] + new_func + t[end:]
    t = t.replace("os.path.exists(pdf_path(d))", "has_pdf(d)")
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("pdf path logic replaced")
else:
    print("already")
