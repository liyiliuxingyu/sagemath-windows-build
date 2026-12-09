from sage.rings.rational_field import QQ
from sage.libs.singular.function_factory import ff
R = QQ['x,y']; x,y = R.gens()
I = R.ideal([x**2])
print('call1', flush=True)
print(ff.polylib__lib.rad_con(R(1), I), flush=True)
print('call2', flush=True)
print(ff.polylib__lib.rad_con(R(1), I), flush=True)
print('call3', flush=True)
print(ff.polylib__lib.rad_con(R(1), I), flush=True)
print('done', flush=True)
