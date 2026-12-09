from sage.rings.rational_field import QQ
from sage.libs.singular.function_factory import ff
R = QQ['x,y']; x,y = R.gens()
print('=== t2 (direct ring decl) ===', flush=True)
print(ff.polylib__lib.t2(R(x+1)), flush=True)
print('=== t3 (create_ring) ===', flush=True)
print(ff.polylib__lib.t3(R(x+1)), flush=True)
