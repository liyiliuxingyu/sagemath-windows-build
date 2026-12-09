from sage.features.ecm import Ecm
print("ecm executable feature:", Ecm().is_present())
from sage.libs.libecm import ecmfactor
res = ecmfactor(999, 0.00)
print("ecmfactor(999, 0):", res)
res2 = ecmfactor(2**67 - 1, 1000)
print("ecmfactor(2^67-1, 1000):", res2)
print("LIBECM OK")
