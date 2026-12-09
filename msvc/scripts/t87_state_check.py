import json
s = json.load(open(r"D:\sn\singular-port\doctest_baseline_state.json", encoding="utf-8"))
for k, v in s["runs"].items():
    rel = v.get("rel", "")
    if any(t in rel for t in ["multi_polynomial_libsingular", "multi_polynomial_ideal", "fraction_field", "bernoulli_mod_p"]):
        print(rel, "|", v.get("status"), "| rc", v.get("rc"), "| tag", v.get("tag"), "| reason", str(v.get("reason"))[:60])
