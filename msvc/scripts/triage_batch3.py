import json, os, re
S = r"D:\sn\singular-port\doctest_baseline_state.json"
L = r"D:\sn\singular-port\doctest_baseline_logs"
s = json.load(open(S, encoding="utf-8"))
fails = [(r.get("rel"), r.get("status"), r.get("rc"), r.get("tests"), r.get("failures")) for r in s["runs"].values() if r.get("status") not in ("ok", "expected")]
for f in fails:
    print("FAIL", f)
print("---- first failure snippets ----")
for rel, st, rc, t, fl in fails:
    path = os.path.join(L, rel.replace("/", "__") + ".log")
    if not os.path.exists(path):
        print(rel, "NO LOG"); continue
    txt = open(path, encoding="utf-8", errors="replace").read()
    m = re.search(r"Failed example:\n(.*?)\n(?:Expected|Exception raised|Got)", txt, re.S)
    first = " ".join(m.group(1).split())[:150] if m else ""
    # first exception type line if any
    em = re.search(r"(ModuleNotFoundError|ImportError|TypeError|ValueError|AssertionError|AttributeError|NameError|OverflowError|OSError|PermissionError|RuntimeError)[^\n]*", txt)
    print(rel, "|", first, "|", (em.group(1) if em else "")[:80])
