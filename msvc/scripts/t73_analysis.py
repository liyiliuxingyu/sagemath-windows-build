import os, re
L = r"D:\sn\singular-port\doctest_baseline_logs"
for rel in ["sage/rings/complex_double.pyx","sage/rings/complex_mpfr.pyx","sage/rings/complex_mpc.pyx","sage/matrix/matrix2.pyx","sage/rings/function_field/drinfeld_modules/drinfeld_module.py","sage/rings/invariants/invariant_theory.py"]:
    p = os.path.join(L, rel.replace("/", "__") + ".log")
    print("="*15, rel, os.path.exists(p))
    if not os.path.exists(p): continue
    txt = open(p, encoding="utf-8", errors="replace").read()
    # last failure block or final lines
    blocks = re.findall(r"Failed example:.*?(?=Failed example:|\*\*\*\*\*\*|\Z)", txt, re.S)
    print("blocks:", len(blocks))
    if blocks:
        print(blocks[-1][:600])
    else:
        print(txt[-600:])
