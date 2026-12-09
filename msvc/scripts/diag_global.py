from sage.rings.rational_field import QQ
from sage.libs.singular.function import lib, singular_function
lib('sagewin.lib')
R = QQ['x,y']; x,y = R.gens()
setp = singular_function('sage_set_poly')
seti = singular_function('sage_set_ideal')
crg = singular_function('sage_cr_global')
print('set:', setp(R(1)), seti(R.ideal([x**2])), flush=True)
print('cr global:', crg(), flush=True)
