
import time, types, sys
t0 = time.time()
ns = {"__name__": "sage_all_candidate", "__file__": r"D:\sn\singular-port\all_candidate.py"}
src = open(r"D:\sn\singular-port\all_candidate.py", encoding="utf-8").read()
exec(compile(src, "all_candidate.py", "exec"), ns)
dt = time.time() - t0
print("import time: %.1fs" % dt)
print("namespace size:", len([k for k in ns if not k.startswith("_")]))
print("failed modules:", len(ns.get("_failed_modules", [])))
for m in ns.get("_failed_modules", [])[:40]:
    print("  FAIL", m[0], "|", m[1], "|", m[2][:100])
checks = ["integrate","limit","solve","simplify","graphs","Graph","DiGraph","Polyhedron","polytopes","latex","plot","plot3d","Matrix","matrix","QQ","ZZ","GF","SR","var","diff","factor","EllipticCurve","NumberField","QuadraticField","CyclotomicField","Partitions","PermutationGroup","Ideal","PolynomialRing","VectorSpace","Integer","Rational","pi","e","I","oo","x","y","z","sin","cos","exp","log","sqrt","zeta","gamma","bessel_J","floor","ceil","max_symbolic"]
missing = [c for c in checks if c not in ns]
print("missing names:", missing)
# quick functional checks
import sage.all  # ensure real sage.all works too (not necessarily)
print("diff:", ns["diff"](ns["x"]**3, ns["x"]))
print("latex:", ns["latex"](ns["x"]**2))
G = ns["Graph"]({1:[2,3]})
print("graph:", G.num_verts(), G.num_edges())
M = ns["matrix"](ns["QQ"], [[1,2],[3,4]])
print("matrix det:", M.det())
print("factor:", ns["factor"](12))
print("GF:", ns["GF"](7)(3))
print("OK")
