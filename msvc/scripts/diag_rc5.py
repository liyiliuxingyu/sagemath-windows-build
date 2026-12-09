from sage.rings.rational_field import QQ
from sage.libs.singular.function_factory import ff
R = QQ['x,y']; x,y = R.gens()
I = R.ideal([x**2])
print('=== nest_cr_arg ===', flush=True)
print(ff.polylib__lib.nest_cr_arg(R(1), I), flush=True)
print('=== nest_cr_arg2 ===', flush=True)
print(ff.polylib__lib.nest_cr_arg2(R(1), I), flush=True)
