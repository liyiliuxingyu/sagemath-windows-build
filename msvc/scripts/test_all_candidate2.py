
import time, traceback
t0 = time.time()
ns = {"__name__": "sage_all_candidate2", "__file__": r"D:\sn\singular-port\all_candidate2.py"}
src = open(r"D:\sn\singular-port\all_candidate2.py", encoding="utf-8").read()
exec(compile(src, "all_candidate2.py", "exec"), ns)
print("import time: %.1fs" % (time.time()-t0))
print("namespace size:", len([k for k in ns if not k.startswith("_")]))
print("failed modules:", len(ns.get("_failed_modules", [])))
for m in ns.get("_failed_modules", [])[:40]:
    print("  FAIL", m[0], "|", m[1], "|", m[2][:100])
checks = ["integrate","limit","solve","simplify","graphs","Graph","Polyhedron","latex","plot3d","Matrix","QQ","ZZ","GF","SR","var","diff","Partitions","PermutationGroup","EllipticCurve","NumberField","QuadraticField","CyclotomicField","Ideal","PolynomialRing","oo","infinity","pi","e","I","sin","zeta","gamma","bessel_J","floor","ceil"]
print("missing names:", [c for c in checks if c not in ns])
def tryit(label, fn):
    try:
        print(label, "->", str(fn())[:120])
    except Exception as ex:
        print(label, "FAILED:", type(ex).__name__, str(ex)[:120])
tryit("diff", lambda: ns["diff"](ns["x"]**3, ns["x"]))
tryit("integrate(call)", lambda: ns["integrate"](ns["x"]**2, ns["x"]))
tryit("Partitions", lambda: ns["Partitions"](5).list())
tryit("PermutationGroup", lambda: ns["PermutationGroup"]([(1,2,3)]).order())
tryit("latex", lambda: ns["latex"](ns["x"]**2))
tryit("graph", lambda: ns["Graph"]({1:[2,3]}).num_edges())
tryit("matrix", lambda: ns["Matrix"](ns["QQ"], [[1,2],[3,4]]).det())
tryit("QuadraticField", lambda: ns["QuadraticField"](5))
print("DONE")
