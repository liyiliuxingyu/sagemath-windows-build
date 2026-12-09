from sage.features.libhomfly import Libhomfly
print("feature:", Libhomfly().is_present())
from sage.libs.homfly import homfly_polynomial_dict, homfly_polynomial_string
trefoil = '1 6 0 1  1 -1  2 1  0 -1  1 1  2 -1 0 1 1 1 2 1'
print("dict:", homfly_polynomial_dict(trefoil))
try:
    homfly_polynomial_string(trefoil)
except NotImplementedError as e:
    print("string guarded:", e)
print("HOMFLY OK")
