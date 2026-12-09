import faulthandler
faulthandler.enable()
from sage.all import *
from sage.rings.polynomial import polynomial_ring as pr

orig_gen = pr.PolynomialRing_generic.gen
def traced_gen(self, n=0):
    try:
        print("TRACE gen on", type(self).__name__, "| base:", self.base_ring(), "| elem_class:", getattr(self, "element_class", None), "| repr:", str(self)[:120], flush=True)
    except Exception as e:
        print("TRACE err", e, flush=True)
    return orig_gen(self, n)
pr.PolynomialRing_generic.gen = traced_gen

K = GF(101**2)
z = K.gen()
print("calling minpoly_over", flush=True)
m = z.minpoly_over(GF(101))
print("m", m, flush=True)
