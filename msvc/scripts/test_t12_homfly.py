from sage.features.libhomfly import Libhomfly
print("feature:", Libhomfly().is_present())
from sage.libs.homfly import homfly_polynomial_string, homfly_polynomial_dict
trefoil = '1 6 0 1  1 -1  2 1  0 -1  1 1  2 -1 0 1 1 1 2 1'
print("string:", homfly_polynomial_string(trefoil))
print("dict:", homfly_polynomial_dict(trefoil))
print("ALL OK")
