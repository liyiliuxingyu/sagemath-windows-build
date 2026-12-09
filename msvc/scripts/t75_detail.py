import os, re
L = r"D:\sn\singular-port\doctest_baseline_logs"
files = [
"sage/matrix/args.pyx","sage/matrix/constructor.pyx","sage/matrix/matrix0.pyx",
"sage/rings/finite_rings/finite_field_ntl_gf2e.py","sage/rings/finite_rings/residue_field.pyx",
"sage/rings/function_field/order_polymod.py","sage/rings/function_field/place_rational.py",
"sage/rings/finite_rings/homset.py","sage/rings/finite_rings/hom_finite_field.pyx",
]
for rel in files:
    p = os.path.join(L, rel.replace("/", "__") + ".log")
    print("="*15, rel)
    if not os.path.exists(p):
        print("NO LOG"); continue
    txt = open(p, encoding="utf-8", errors="replace").read()
    m = re.search(r"Failed example:.*?(?=Failed example:|\*\*\*\*\*\*|\Z)", txt, re.S)
    print(m.group(0)[:800] if m else "none")
