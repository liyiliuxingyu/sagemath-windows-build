import json
exp = json.load(open(r"D:\sn\singular-port\doctest_baseline_expected.json", encoding="utf-8"))
print(len(exp))
for k in sorted(exp): print(k, "|", exp[k][:80])
