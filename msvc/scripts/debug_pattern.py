import re
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\libs\gap\element.pyx"
t = open(p, encoding="utf-8", errors="replace").read()
print("file chars:", len(t))
pat = re.compile(r'(?s)(?:r|R)?("""|\x27\x27\x27)(.*?)\1')
ms = list(pat.finditer(t))
print("matches:", len(ms))
for m in ms[:5]:
    d = m.group(2)
    print("doc at", t[:m.start()].count(chr(10))+1, "len", len(d), "has sage:", "sage:" in d)
print("triple count:", t.count('"""'))
