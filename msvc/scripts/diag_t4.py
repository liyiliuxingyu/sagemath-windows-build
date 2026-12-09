from sage.rings.rational_field import QQ
from sage.libs.singular.function_factory import ff
R = QQ['x,y']; x,y = R.gens()
print(ff.polylib__lib.t4(R(x+1)), flush=True)
