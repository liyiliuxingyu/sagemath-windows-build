from sage.rings.rational_field import QQ
from sage.libs.singular.function_factory import ff
R = QQ['x,y']; x,y = R.gens()
I = R.ideal([x**2])
print('calling rc_twice', flush=True)
print(ff.polylib__lib.rc_twice(R(1), I), flush=True)
