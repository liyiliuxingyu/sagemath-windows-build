from sage.rings.rational_field import QQ
from sage.libs.singular.function_factory import ff
R = QQ['x,y']; x,y = R.gens()
print('=== id_poly nested ===', flush=True)
print(ff.polylib__lib.nest_id(R(x+1)), flush=True)
print('=== cr_only ===', flush=True)
print(ff.polylib__lib.cr_only(R(x+1)), flush=True)
