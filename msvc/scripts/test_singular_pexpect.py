
from sage.all import *
print("sage version:", version())

# feature
from sage.features.singular import Singular as SingFeature
print("feature plural:", SingFeature().is_present())

# pexpect interface
from sage.interfaces.singular import singular
print("singular object:", singular)
if singular is None:
    print("ERROR: singular is None")
else:
    print("is_running:", singular.is_running())
    print("2+3 =>", singular('2+3'))
    print("eval =>", singular.eval('ring r=0,(x,y),lp; ideal I=x2-y, y2-x; std(I);'))

# algorithm='singular' through the pexpect interface
R = PolynomialRing(QQ, 2, names=('x','y'))
x, y = R.gens()
I = Ideal([x*y-1, (x-2)**2+(y-1)**2-1])
try:
    print("gb singular: =>", I.groebner_basis(algorithm='singular'))
except Exception as e:
    import traceback; traceback.print_exc()
print("gb libsingular =>", I.groebner_basis())
if singular is not None:
    singular.quit()
print("DONE")
