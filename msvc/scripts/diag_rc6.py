from sage.rings.rational_field import QQ
from sage.libs.singular.function_factory import ff
R = QQ['x,y']; x,y = R.gens()
print('=== nest_local ===', flush=True)
print(ff.polylib__lib.nest_local(), flush=True)
