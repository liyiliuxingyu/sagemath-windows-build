import sys
from sage.rings.polynomial.polynomial_ring import PolynomialRing_dense_mod_n as C
from sage.rings.finite_rings.integer_mod_ring import IntegerModRing
import inspect
print("platform", sys.platform)
src = inspect.getsource(C._implementation_names_impl)
print(src[-800:])
print("result big:", C._implementation_names_impl(None, IntegerModRing(2**61-1), False))
print("result small:", C._implementation_names_impl(None, IntegerModRing(10), False))
