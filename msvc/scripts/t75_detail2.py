import os, re
L = r"D:\sn\singular-port\doctest_baseline_logs"
for rel in ["sage/matrix/constructor.pyx", "sage/rings/finite_rings/hom_finite_field.pyx", "sage/rings/function_field/place_rational.py", "sage/rings/finite_rings/homset.py"]:
    p = os.path.join(L, rel.replace("/", "__") + ".log")
    txt = open(p, encoding="utf-8", errors="replace").read()
    print("="*15, rel)
    blocks = re.findall(r"Failed example:.*?(?=Failed example:|\*\*\*\*\*\*|\Z)", txt, re.S)
    for b in blocks[:3]:
        print(b[:1000])
