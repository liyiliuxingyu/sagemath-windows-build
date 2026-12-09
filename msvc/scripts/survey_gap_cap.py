import json
base = r"D:\sn\singular-port"
state = json.load(open(base + r"\doctest_baseline_state.json", encoding="utf-8"))["runs"]
print("=== gap-related baseline entries ===")
for rel, v in sorted(state.items(), key=lambda kv: kv[1]["rel"]):
    if "gap" in v["rel"].lower():
        print(" -", v["rel"], "|", v["status"], "| rc", v["rc"], "| tests", v["tests"], "| failures", v["failures"])
cap = json.load(open(base + r"\capability_matrix.json", encoding="utf-8"))
print()
print("=== capability absent features ===")
for f in cap.get("absent", []):
    print(" -", f)