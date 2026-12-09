
from sage.all import *
import traceback
R = PolynomialRing(QQ, 2, names=('x','y'))
x, y = R.gens()
I = Ideal([x*y-1, (x-2)**2+(y-1)**2-1])
try:
    I.groebner_basis(proof=False)
except Exception:
    traceback.print_exc()
print("---- default ----")
print(I.groebner_basis())
print("---- algorithm singular ----")
print(I.groebner_basis(algorithm='singular'))
