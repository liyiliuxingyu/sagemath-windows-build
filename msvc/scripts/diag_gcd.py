import traceback
from sage.rings.rational_field import QQ
from sage.rings.finite_rings.finite_field_constructor import GF
from sage.libs.singular.function import singular_function
print('=== gcd QQ ===', flush=True)
R = QQ['x,y']; x,y = R.gens()
try:
    g = singular_function('gcd')(x**2 - y**2, x*y)
    print('gcd:', g, flush=True)
except Exception:
    traceback.print_exc()
print('=== ideal radical simpler ===', flush=True)
try:
    I = R.ideal([x**2, x*y])
    print('radical:', I.radical(), flush=True)
except Exception:
    traceback.print_exc()
print('=== radical squarefree ===', flush=True)
try:
    I = R.ideal([x*y, x**2 - y**2])
    print('radical:', I.radical(), flush=True)
except Exception:
    traceback.print_exc()
print('=== gcd GF(32003) ===', flush=True)
F = GF(32003)
RF = F['u,v']; u,v = RF.gens()
try:
    print('gcd F:', singular_function('gcd')(u**2 - v**2, u*v), flush=True)
except Exception:
    traceback.print_exc()
print('=== radical GF ===', flush=True)
try:
    print('radical F:', RF.ideal([u**2 - v**2, u*v]).radical(), flush=True)
except Exception:
    traceback.print_exc()
