import json, os, collections
S = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\doctest_baseline_state.json"
E = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\doctest_baseline_expected.json"
C = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\capability_matrix.json"
s = json.load(open(S, encoding="utf-8"))
exp = json.load(open(E, encoding="utf-8"))
cap = json.load(open(C, encoding="utf-8"))
runs = sorted(s["runs"].values(), key=lambda r: r.get("rel", ""))

def cat(r):
    rc = r.get("rc"); st = r.get("status")
    if st == "timeout" or rc == "TIMEOUT": return "timeout"
    if rc == 3221226505: return "crash-stack"
    if rc == 3221225477: return "crash-av"
    if rc == 3: return "aborted"
    return "test-fail"

groups = collections.defaultdict(list)
for r in runs:
    if r.get("status") in ("ok", "expected"): continue
    groups[cat(r)].append(r)
print("=== non-expected failures ===")
for g, items in groups.items():
    print("##", g, len(items))
    for r in items:
        print("  ", r.get("rel"), "rc=", r.get("rc"), "tests=", r.get("tests"), "fails=", r.get("failures"))
print()
print("=== expected entries:", len(exp))
for k, v in sorted(exp.items()):
    print("  ", k, "|", v)
print()
print("=== absent features:", len(cap["absent"]))
print("  ", ", ".join(sorted(cap["absent"])))
