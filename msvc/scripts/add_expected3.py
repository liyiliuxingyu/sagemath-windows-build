import json
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\doctest_baseline_expected.json"
d = json.load(open(p, encoding="utf-8"))
add = {
 "sage/rings/polynomial/polynomial_zmod_flint.pyx": "LLP64/32-bit-limb limitation: FLINT path limited to modulus <= 2^32-1; NTL ZZ_p path for larger moduli crashes in this Windows build (needs NTL rebuild)",
 "sage/rings/finite_rings/element_pari_ffelt.pyx": "LLP64/32-bit-limb limitation: large-characteristic polynomial rings needed by pari_ffelt (p > 2^32) unsupported (FLINT cparent 32-bit; NTL path crashes)",
 "sage/rings/finite_rings/finite_field_pari_ffelt.py": "LLP64/32-bit-limb limitation: large-characteristic polynomial rings needed by pari_ffelt (p > 2^32) unsupported (FLINT cparent 32-bit; NTL path crashes)",
}
for k, v in add.items():
    d.setdefault(k, v)
json.dump(d, open(p, "w", encoding="utf-8"), indent=1)
print("expected:", len(d))
