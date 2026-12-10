import re, sys, doctest
print("import sage.all", flush=True)
import sage.all
src_path = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\libs\gap\element.pyx"
text = open(src_path, encoding="utf-8", errors="replace").read()
# extract docstrings in source order
pattern = re.compile(r'(?s)(?:r|R)?("""|\x27\x27\x27)(.*?)\1')
parser = doctest.DocTestParser()
examples = []
for m in pattern.finditer(text):
    line = text[:m.start()].count("\n") + 1
    doc = m.group(2)
    try:
        exs = parser.get_examples(doc)
    except Exception:
        continue
    for ex in exs:
        examples.append((line, ex.source))
print("total examples:", len(examples), flush=True)
ns = dict(vars(sage.all))
count = 0
for line, src in examples:
    count += 1
    first = src.strip().split("\n")[0][:110]
    print("EX", count, "line", line, repr(first), flush=True)
    try:
        code = compile(src, "<ex-%d>" % count, "single")
        exec(code, ns)
    except BaseException as e:
        print("EX", count, "raised", type(e).__name__, str(e)[:100], flush=True)
print("ALL DONE", count, flush=True)
