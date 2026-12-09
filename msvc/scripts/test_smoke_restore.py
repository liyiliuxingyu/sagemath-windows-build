
from sage.all import matrix, ZZ, EllipticCurve, GF
print("imports ok")
print("LLL:", matrix(ZZ, [[10,11,12],[20,21,22],[30,31,32]]).LLL().is_LLL_reduced())
print("eclib:", EllipticCurve('37a1').regulator())
print("meataxe:", type(matrix(GF(25,'a'),2,2,[1,2,3,4])).__name__)
import fpylll; print("fpylll:", fpylll.__version__)
from sage.interfaces.four_ti_2 import four_ti_2
print("4ti2:", four_ti_2.graver([1,2,3]).nrows())
print("DONE")
