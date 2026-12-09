import os, json, re

base = r"D:\sn\singular-port"
logs = os.path.join(base, "doctest_baseline_logs")
state = json.load(open(os.path.join(base, "doctest_baseline_state.json"), encoding="utf-8"))["runs"]
exp = json.load(open(os.path.join(base, "doctest_baseline_expected.json"), encoding="utf-8"))

def first_fail_block(path):
    if not os.path.exists(path):
        return "  (log missing)"
    txt = open(path, encoding="utf-8", errors="replace").read()
    i = txt.find("Failed example:")
    if i < 0:
        return "  (no Failed example block)"
    block = txt[max(0, i-200): i+700]
    return "\n".join("  " + ln for ln in block.splitlines())

print("=== test-fail / aborted summaries (from baseline logs) ===")
for rel, v in sorted(state.items(), key=lambda kv: kv[1]["rel"]):
    if v["status"] == "ok" or v["rel"] in exp:
        continue
    if v["status"] in ("timeout",):
        print()
        print("###", v["rel"], "|", v["status"])
        continue
    print()
    print("###", v["rel"], "|", v["status"], "| rc", v["rc"], "| failures", v["failures"])
    print(first_fail_block(v["log"]))