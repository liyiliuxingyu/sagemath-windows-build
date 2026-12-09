import json
s = json.load(open(r"D:\sn\singular-port\doctest_baseline_state.json", encoding="utf-8"))
av = []
for k, v in s["runs"].items():
    if str(v.get("rc")) in ("3221225477", "-1073741819", "3221226505", "-1073740791") or v.get("status") in ("crash-av", "crash-stack"):
        av.append((v.get("rel"), v.get("status"), v.get("rc"), v.get("tag")))
for a in sorted(av): print(a)
