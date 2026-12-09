
from sage.all import *
R = PolynomialRing(QQ, 2, names=('x','y'))
x, y = R.gens()
I = Ideal([x*y-1, (x-2)**2+(y-1)**2-1])
try:
    print("proof=False gb:", I.groebner_basis(proof=False))
except Exception as e:
    print("proof=False FAILED:", type(e).__name__, str(e)[:200])
try:
    print("proof=True gb:", I.groebner_basis())
except Exception as e:
    print("proof=True FAILED:", type(e).__name__, str(e)[:200])
try:
    print("msolve gb:", I.groebner_basis(algorithm='msolve', proof=False))
except Exception as e:
    print("msolve FAILED:", type(e).__name__, str(e)[:200])
