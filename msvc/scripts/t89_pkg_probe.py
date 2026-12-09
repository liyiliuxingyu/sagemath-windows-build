import faulthandler
faulthandler.enable()
from sage.libs.gap.libgap import libgap
print("GAP packages probe", flush=True)
for pkg in ["Gauss", "atlasrep", "orb", "deepthought", "hap"]:
    try:
        r = libgap.LoadPackage(pkg, False)
        print(pkg, "->", r, flush=True)
    except Exception as e:
        print(pkg, "EXC", type(e).__name__, str(e)[:120], flush=True)
print("DONE", flush=True)
