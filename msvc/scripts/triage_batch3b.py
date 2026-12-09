import json, os, re
S = r"D:\sn\singular-port\doctest_baseline_state.json"
L = r"D:\sn\singular-port\doctest_baseline_logs"
s = json.load(open(S, encoding="utf-8"))
runs = list(s["runs"].values())
bad = [x for x in runs if x.get("status") not in ("ok", "expected")]
print("bad:", len(bad))
# sample first failure line for a few representative files
samples = [
 "sage/rings/finite_rings/complex_double.pyx",
 "sage/rings/complex_double.pyx",
 "sage/rings/factorint_pari.pyx",
 "sage/rings/infinity.py",
 "sage/rings/integer.pyx",
 "sage/rings/finite_rings/residue_field.pyx",
 "sage/rings/finite_rings/hom_finite_field.pyx",
 "sage/rings/algebraic_closure_finite_field.py",
 "sage/rings/bernoulli_mod_p.pyx",
]
for rel in samples:
    path = os.path.join(L, rel.replace("/", "__") + ".log")
    if not os.path.exists(path):
        print(rel, "NO LOG"); continue
    txt = open(path, encoding="utf-8", errors="replace").read()
    m = re.search(r"Failed example:\n\s*(.*?)\n(?:Expected|Exception raised|Got)", txt, re.S)
    first = " ".join(m.group(1).split())[:120] if m else ""
    em = re.search(r"(\w+Error|\w+Exception)[^\n]{0,120}", txt)
    print("|", rel, "|", first, "|", (em.group(0)[:100] if em else "")[:100])
