
from sage.all import EllipticCurve, QQ
from sage.libs.eclib import mwrank
print("import sage.libs.eclib.mwrank: OK")
def tryit(label, fn):
    try: print(label, "->", str(fn())[:170], flush=True)
    except Exception as ex: print(label, "FAILED:", type(ex).__name__, str(ex)[:170], flush=True)
tryit("eclib feature", lambda: __import__("sage.features.eclib", fromlist=["eclib"]).eclib().is_present())
E = EllipticCurve('37a1')
tryit("rank", lambda: E.rank())
tryit("regulator", lambda: E.regulator())
tryit("saturation", lambda: E.saturation())
tryit("gens", lambda: E.gens())
F = EllipticCurve('389a1')
tryit("389 rank", lambda: F.rank())
tryit("389 regulator", lambda: F.regulator())
tryit("389 gens", lambda: F.gens())
tryit("mwrank", lambda: mwrank.mwrank('37a1'))
print("DONE")
