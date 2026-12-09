import json
s = json.load(open(r"D:snsingular-portdoctest_baseline_state.json"))
for k, v in s["runs"].items():
    if "temporary_file" in k:
        print(k, "->", v.get("status"), v.get("rc"), v.get("tag"), v.get("time"))
