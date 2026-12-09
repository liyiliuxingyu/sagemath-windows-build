from sage.all import *
tests = []
try:
    F = GF(9, 'a'); a = F.gen(); tests.append(("GF(9)", str(F), str(a**2)))
except Exception as e:
    tests.append(("GF(9)", "ERR " + type(e).__name__ + ": " + str(e)[:80], ""))
try:
    F2 = GF(9, modulus='first_lexicographic'); b = F2.gen(); tests.append(("GF(9, first_lexicographic)", str(F2), str(b**2)))
except Exception as e:
    tests.append(("GF(9, first_lexicographic)", "ERR " + type(e).__name__ + ": " + str(e)[:80], ""))
try:
    R = PolynomialRing(GF(5), 'x'); x = R.gen(); f = (x**2 + 1).factor(); tests.append(("GF(5)[x] factor", str(f), ""))
except Exception as e:
    tests.append(("GF(5)[x] factor", "ERR " + type(e).__name__ + ": " + str(e)[:80], ""))
try:
    F4 = GF(2**8); c = F4.gen(); tests.append(("GF(256)", str(F4), str(c**3 + c)))
except Exception as e:
    tests.append(("GF(256)", "ERR " + type(e).__name__ + ": " + str(e)[:80], ""))
for t in tests:
    print(t, flush=True)
from sage.features.sagemath import sage__libs__linbox
print("sage.libs.linbox present:", sage__libs__linbox().is_present().is_present, flush=True)
print("DONE", flush=True)
