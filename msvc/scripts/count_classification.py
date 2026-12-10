import re
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\unbuilt_modules_classified.md"
t = open(p, encoding="utf-8").read()
rows = [l for l in t.splitlines() if l.startswith("| ") and not l.startswith("| # |") and not l.startswith("|---")]
from collections import Counter
c = Counter()
action = Counter()
for l in rows:
    cells = [x.strip() for x in l.strip().strip("|").split("|")]
    if len(cells) < 5:
        continue
    reasons = cells[2].lower()
    for key in ("gap", "ecl", "posix", "coxeter3", "libbraiding", "libhomfly", "lcalc", "libecm", "sirocco", "mcqd", "rankwidth", "givaro", "pbori", "palp", "fflas", "linbox"):
        if key in reasons:
            c[key] += 1
    action[cells[4]] += 1
print("rows:", len(rows))
print("reason counts:", dict(c))
print("action groups:")
for k, v in action.most_common():
    print("  %4d  %s" % (v, k))
