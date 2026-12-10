import re, sys, doctest
print("import sage.all", flush=True)
import sage.all
from sage.doctest.parsing import SageDocTestParser
src_path = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\libs\gap\element.pyx"
text = open(src_path, encoding="utf-8", errors="replace").read()
pat = re.compile(r'(?s)(?:r|R)?("""|\x27\x27\x27)(.*?)\1')
parser = SageDocTestParser(tuple(["sage"]))
examples = []
for m in pat.finditer(text):
    line = text[:m.start()].count("\n") + 1
    d = m.group(2)
    try:
        parts = parser.parse(d, "doc-%d" % line)
    except Exception as e:
        print("parse error line", line, type(e).__name__, e, flush=True)
        continue
    for p in parts:
        if isinstance(p, doctest.Example):
            examples.append((line, p))
print("total examples:", len(examples), flush=True)
ns = dict(vars(sage.all))
count = 0
for line, ex in examples:
    count += 1
    first = ex.source.strip().split("\n")[0][:110]
    print("EX", count, "line", line, repr(first), flush=True)
    try:
        code = compile(ex.source, "<ex-%d>" % count, "single")
        exec(code, ns)
    except BaseException as e:
        print("EX", count, "raised", type(e).__name__, str(e)[:100], flush=True)
print("ALL DONE", count, flush=True)
