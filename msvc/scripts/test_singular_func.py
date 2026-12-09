import sys, faulthandler
faulthandler.enable()
print('step0', flush=True)
import sage.all as sage
print('step1 sage ok', flush=True)
from sage.libs.singular.function import singular_function
print('step2 function ok', flush=True)
R = sage.PolynomialRing(sage.QQ, 'x,y')
x,y = R.gens()
I = R.ideal([x**2 + y**2, x*y])
print('I =', I, flush=True)
std = singular_function('std')
print('std(I) =', std(I), flush=True)
sg = singular_function('slimgb')
print('slimgb(I) =', sg(I), flush=True)
print('groebner_basis:', I.groebner_basis(), flush=True)
print('ALL OK', flush=True)
