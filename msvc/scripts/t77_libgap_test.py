from sage.libs.gap.libgap import libgap
for pkg in ["gauss", "orb"]:
    try:
        r = libgap.eval('LoadPackage("%s")' % pkg)
        print(pkg, "->", r, flush=True)
    except Exception as e:
        print(pkg, "ERR", type(e).__name__, str(e)[:200], flush=True)
try:
    print("gauss func bound:", libgap.eval('IsBound(SymmetricDifferenceOfOrderedSetsOfSmallIntegers)'), flush=True)
except Exception as e:
    print("bound ERR", str(e)[:150], flush=True)
print("DONE", flush=True)
