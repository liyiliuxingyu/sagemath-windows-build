
from sage.all import *
print("sage.all imported")
try:
    from sage.interfaces.singular import singular
    print("singular interface:", singular)
except Exception as e:
    print("singular import failed:", e)
try:
    from sage.libs.singular.function import lib as singular_lib
    print("libsingular ok")
except Exception as e:
    print("libsingular failed:", type(e).__name__, e)
R = PolynomialRing(QQ, 2, names=('x','y'))
x, y = R.gens()
I = Ideal([x*y-1, (x-2)**2+(y-1)**2-1])
try:
    print("gb QQ:", I.groebner_basis())
except Exception as e:
    import traceback; traceback.print_exc()
S = PolynomialRing(GF(101), 2, names=('a','b'))
a, b = S.gens()
try:
    print("gb GF:", Ideal([a**2-b, b**2-a]).groebner_basis())
except Exception as e:
    import traceback; traceback.print_exc()
try:
    print("uni number field:", NumberField(x**2 - 2) if False else "skip")
except Exception as e:
    print(e)
T = PolynomialRing(QQ, names=('z',))
z = T.gen()
print("nf:", NumberField(z**2 - 2, 'alpha').discriminant())
