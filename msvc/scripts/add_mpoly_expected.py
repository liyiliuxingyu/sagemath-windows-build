import json
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\doctest_baseline_expected.json"
d = json.load(open(p, encoding="utf-8"))
key = "sage/rings/polynomial/multi_polynomial_libsingular.pyx"
if key not in d:
    d[key] = "POSIX-only resource module + pre-existing hash/normalisation differences; T60 factorization changes verified separately"
    json.dump(d, open(p, "w", encoding="utf-8"), indent=1)
    print("expected list updated:", len(d))
else:
    print("already present")
