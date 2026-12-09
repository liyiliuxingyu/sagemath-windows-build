
import time
t0 = time.time()
ns = {"__name__": "sage_all_candidate3", "__file__": r"D:\sn\singular-port\all_candidate3.py"}
src = open(r"D:\sn\singular-port\all_candidate3.py", encoding="utf-8").read()
exec(compile(src, "all_candidate3.py", "exec"), ns)
print("import time: %.1fs" % (time.time()-t0))
print("namespace size:", len([k for k in ns if not k.startswith("_")]))
print("failed modules:", [(m[0], m[1]) for m in ns.get("_failed_modules", [])][:10])
def tryit(label, fn):
    try:
        print(label, "->", str(fn())[:150])
    except Exception as ex:
        print(label, "FAILED:", type(ex).__name__, str(ex)[:150])
x = ns["x"]
for name in ["integrate","limit","solve","simplify","sum","desolve","oo","infinity","pi","e","I","PermutationGroup","Graph"]:
    print("has", name, ":", name in ns)
tryit("integrate sin", lambda: ns["integrate"](ns["sin"](x), x))
tryit("integrate exp(-x^2) 0..oo", lambda: ns["integrate"](ns["exp"](-x**2), x, 0, ns["oo"]))
tryit("limit", lambda: ns["limit"](ns["sin"](x)/x, x, 0))
tryit("solve", lambda: ns["solve"](x**2 - 2 == 0, x))
tryit("simplify", lambda: ns["simplify"]((ns["sin"](x))**2 + (ns["cos"](x))**2))
tryit("PermutationGroup", lambda: ns["PermutationGroup"]([(1,2,3)]).order())
tryit("Graph.automorphism_group", lambda: ns["Graph"]({1:[2,3]}).automorphism_group().order())
print("DONE")
