from sage.rings.rational_field import QQ
from sage.libs.singular.function_factory import ff
R = QQ['x,y']; x,y = R.gens()
I = R.ideal([x**2])
print('=== direct cr_arg3 ===', flush=True)
print(ff.polylib__lib.cr_arg3(R(x+1), I), flush=True)
