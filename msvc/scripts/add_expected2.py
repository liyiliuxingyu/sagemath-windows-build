import json
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\doctest_baseline_expected.json"
d = json.load(open(p, encoding="utf-8"))
add = {
 "sage/rings/finite_rings/element_givaro.pyx": "givaro implementation not built on Windows (optional library)",
 "sage/rings/finite_rings/finite_field_givaro.py": "givaro implementation not built on Windows (optional library)",
 "sage/rings/finite_rings/hom_finite_field_givaro.pyx": "givaro implementation not built on Windows (optional library)",
 "sage/rings/finite_rings/residue_field_givaro.pyx": "givaro implementation not built on Windows (optional library)",
 "sage/rings/factorint_pari.pyx": "POSIX-only cysignals.alarm module (interruptible doctests)",
}
for k, v in add.items():
    d.setdefault(k, v)
json.dump(d, open(p, "w", encoding="utf-8"), indent=1)
print("expected entries:", len(d))
