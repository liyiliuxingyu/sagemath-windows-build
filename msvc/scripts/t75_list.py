import re
p = r"D:\sn\singular-port\T59_DOCTEST_CLASSIFICATION.md"
txt = open(p, encoding="utf-8").read()
rows = [l for l in txt.splitlines() if l.startswith("| sage/")]
print("=== test-fail")
for l in rows:
    parts = [x.strip() for x in l.strip("|").split("|")]
    if len(parts) >= 3 and parts[2] == "test-fail":
        print(parts[0], "| rc", parts[3], "| fails", parts[5] if len(parts)>5 else "")
