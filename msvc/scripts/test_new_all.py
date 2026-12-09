
import time
t0 = time.time()
import sage.all as s
print("import time: %.1fs" % (time.time()-t0))
pub = [k for k in dir(s) if not k.startswith("_")]
print("namespace size:", len(pub))
print("failed modules:", [(m[0], m[1]) for m in getattr(s, "_failed_modules", [])][:10])
checks = ["integrate","oo","infinity","graphs","Graph","latex","plot3d","Partitions","PermutationGroup","Polyhedron","Matrix","QQ","ZZ","CC","RR","I","i","pi","e","var","x","diff","solve","limit","simplify","sum","desolve","sin","zeta","bessel_J","EllipticCurve","NumberField","CyclotomicField","factor","GF","PolynomialRing","VectorSpace","BooleanPolynomialRing"]
print("missing:", [c for c in checks if not hasattr(s, c)])
def tryit(label, fn):
    try:
        print(label, "->", str(fn())[:130])
    except Exception as ex:
        print(label, "FAILED:", type(ex).__name__, str(ex)[:120])
x = s.x
tryit("integrate x^2", lambda: s.integrate(x**2, x))
tryit("integrate sin", lambda: s.integrate(s.sin(x), x))
tryit("integrate exp(-x^2) 0 oo", lambda: s.integrate(s.exp(-x**2), x, 0, s.oo))
tryit("diff", lambda: s.diff(x**3, x))
tryit("latex", lambda: s.latex(x**2))
tryit("Partitions", lambda: s.Partitions(5).list())
tryit("Graph", lambda: s.Graph({1:[2,3]}).num_edges())
tryit("Matrix det", lambda: s.Matrix(s.QQ, [[1,2],[3,4]]).det())
tryit("oo type", lambda: (s.oo, type(s.oo)))
tryit("CC/RR", lambda: (s.CC(1,2), s.RR(3)/2))
print("DONE")
