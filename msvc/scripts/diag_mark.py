from sage.rings.rational_field import QQ
from sage.libs.singular.function_factory import ff
R = QQ['x,y']; x,y = R.gens()
I = R.ideal([x**2])
print('calling radical', flush=True)
print(ff.primdec__lib.radical(I))
