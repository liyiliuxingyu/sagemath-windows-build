from sage.rings.rational_field import QQ
from sage.libs.singular.function import lib, singular_function
lib('polylib.lib')
R=QQ['x,y']; x,y=R.gens()
I=R.ideal([x*y])
print('tparam2:', singular_function('tparam2')(I), flush=True)
print('tparam3:', singular_function('tparam3')(I), flush=True)
