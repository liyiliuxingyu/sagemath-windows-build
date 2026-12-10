import json
s = json.load(open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\doctest_baseline_state.json"))
print("total keys:", len(s["runs"]))
hits = [(k, v.get("status"), v.get("tag"), v.get("time")) for k, v in s["runs"].items() if "temporary" in k]
print("temporary hits:", hits)
exp = json.load(open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\doctest_baseline_expected.json"))
print("expected entries:", len(exp))
# check whether rel values stored
for k, v in list(s["runs"].items())[:3]:
    print("sample key:", k[:100], "| rel:", v.get("rel"))
