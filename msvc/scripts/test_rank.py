print('R0', flush=True)
from sage.schemes.elliptic_curves.constructor import EllipticCurve
E = EllipticCurve([0, 0, 1, -1, 0])
print('R1 torsion order:', E.torsion_order(), flush=True)
try:
    print('R2 rank:', E.rank(), flush=True)
except Exception as e:
    print('R2 rank failed:', type(e).__name__, e, flush=True)
try:
    print('R3 isogeny class:', E.isogeny_class().curves, flush=True)
except Exception as e:
    print('R3 isogeny class failed:', type(e).__name__, e, flush=True)
try:
    print('R4 lseries:', E.lseries().dokchitser()(1), flush=True)
except Exception as e:
    print('R4 lseries failed:', type(e).__name__, e, flush=True)
