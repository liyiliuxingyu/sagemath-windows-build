
import warnings
with warnings.catch_warnings(record=True) as w:
    warnings.simplefilter("always")
    import sage.all as s
    print("warnings:", len(w))
    for x in w[:15]:
        print("  W:", str(x.message)[:160])

for name in ["integrate","limit","sum","solve","simplify","latex","graphs","Polyhedron","polytopes","BooleanPolynomialRing","plot3d","var","diff","factor","GF"]:
    print("has", name, ":", hasattr(s, name))
print("all len:", len(getattr(s, "__all__", [])))
print("integrate in all:", "integrate" in getattr(s,"__all__",[]))
