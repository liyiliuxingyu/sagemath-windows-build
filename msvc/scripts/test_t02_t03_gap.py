import sys
print("import sage.all", flush=True)
import sage.all
from sage.libs.gap.libgap import libgap
print("libgap imported", flush=True)
tests = [
    ("1+2", lambda: libgap(1 + 2)),
    ("2^10", lambda: libgap(2) ** 10),
    ("Factorial(10)", lambda: libgap.eval("Factorial(10)")),
    ("list", lambda: libgap.eval("[1,2,3]")),
    ("List i->i^2", lambda: libgap.eval("List([1..5], i->i^2)")),
    ("GF(5)", lambda: libgap.eval("GF(5)")),
    ("SymmetricGroup(4)", lambda: libgap.eval("SymmetricGroup(4)")),
    ("Size(S4)", lambda: libgap.eval("Size(SymmetricGroup(4))")),
    ("IsPermGroup", lambda: libgap.eval("IsPermGroup(SymmetricGroup(4))")),
    ("String", lambda: libgap.eval("String(12345)")),
]
for name, fn in tests:
    try:
        r = fn()
        print("T02", name, "=", r, flush=True)
    except BaseException as e:
        print("T02", name, "FAILED:", type(e).__name__, e, flush=True)
print("T02 DONE", flush=True)

# T03: Sage permutation groups
try:
    from sage.groups.perm_gps.permgroup import PermutationGroup
    from sage.groups.perm_gps.permgroup_element import PermutationGroupElement
    G = PermutationGroup([(1,2,3,4)])
    print("T03 PermutationGroup:", G, flush=True)
    print("T03 order:", G.order(), flush=True)
    print("T03 element:", G.gen(0), flush=True)
    g = G.gen(0)
    print("T03 g^4:", g ** 4, flush=True)
    print("T03 is_abelian:", G.is_abelian(), flush=True)
    S4 = PermutationGroup([(1,2), (1,2,3,4)])
    print("T03 S4 order:", S4.order(), flush=True)
except BaseException as e:
    import traceback
    traceback.print_exc()
    print("T03 FAILED:", type(e).__name__, e, flush=True)
print("ALL DONE", flush=True)
