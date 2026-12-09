import os, re
L = r"D:\sn\singular-port\doctest_baseline_logs"
files = [
"sage/matrix/args.pyx","sage/matrix/constructor.pyx","sage/matrix/matrix0.pyx","sage/matrix/matrix1.pyx",
"sage/rings/algebraic_closure_finite_field.py","sage/rings/complex_arb.pyx",
"sage/rings/finite_rings/element_givaro.pyx","sage/rings/finite_rings/finite_field_constructor.py",
"sage/rings/finite_rings/finite_field_givaro.py","sage/rings/finite_rings/finite_field_ntl_gf2e.py",
"sage/rings/finite_rings/hom_finite_field.pyx","sage/rings/finite_rings/hom_finite_field_givaro.pyx",
"sage/rings/finite_rings/homset.py","sage/rings/finite_rings/residue_field.pyx",
"sage/rings/finite_rings/residue_field_givaro.pyx","sage/rings/function_field/derivations.py",
"sage/rings/function_field/order_polymod.py","sage/rings/function_field/place_rational.py",
"sage/rings/infinity.py","sage/rings/integer.pyx",
]
for rel in files:
    p = os.path.join(L, rel.replace("/", "__") + ".log")
    if not os.path.exists(p):
        print("|", rel, "| NO LOG"); continue
    txt = open(p, encoding="utf-8", errors="replace").read()
    m = re.search(r"Failed example:\n\s*(.*?)\n(?:Expected|Exception raised|Got)", txt, re.S)
    first = " ".join(m.group(1).split())[:100] if m else ""
    em = re.search(r"(ModuleNotFoundError|ImportError|TypeError|ValueError|AssertionError|AttributeError|NameError|OSError|RuntimeError)[^\n]{0,90}", txt)
    print("|", rel, "|", first, "|", (em.group(0)[:80] if em else ""))
