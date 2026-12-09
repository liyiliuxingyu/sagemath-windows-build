from sage.rings.finite_rings.finite_field_constructor import GF
F=GF(2**8,'b'); R=F['x']; x=R.gen()
print((x**4-1).factor())
print("OK")
