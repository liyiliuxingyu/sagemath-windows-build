import re, doctest
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\libs\gap\element.pyx"
t = open(p, encoding="utf-8", errors="replace").read()
pat = re.compile(r'(?s)(?:r|R)?("""|\x27\x27\x27)(.*?)\1')
parser = doctest.DocTestParser()
n_sage = 0
n_ex = 0
errors = 0
for m in pat.finditer(t):
    d = m.group(2)
    if "sage:" in d:
        n_sage += 1
        try:
            exs = parser.get_examples(d)
            n_ex += len(exs)
        except Exception as e:
            errors += 1
            if errors <= 3:
                print("parser error:", type(e).__name__, e)
print("docs with sage:", n_sage, "examples:", n_ex, "errors:", errors)
