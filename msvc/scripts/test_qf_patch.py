
from sage.rings.real_lazy import LazyFieldElement
import sage.rings.number_field.number_field_morphisms as nfm
import sage.rings.number_field.number_field as nf

_orig = nfm.root_from_approx

def patched(f, a):
    if isinstance(a, LazyFieldElement):
        return a
    return _orig(f, a)

nfm.root_from_approx = patched
nf.root_from_approx = patched

from sage.all import QQ, NumberField
R = QQ['x']; f = R([-QQ(5), 0, 1])
K = NumberField(f, 'a', check=False, embedding=__import__('sage.rings.real_lazy', fromlist=['RLF']).RLF(5).sqrt())
print("K:", K)
print("K.gen():", K.gen())
print("K embedding:", K.coerce_embedding())
print("RR(K.gen()):", __import__('sage.all', fromlist=['RR']).RR(K.gen()))
print("QuadraticField(5):", __import__('sage.all', fromlist=['QuadraticField']).QuadraticField(5))
print("QuadraticField(5).gen():", __import__('sage.all', fromlist=['QuadraticField']).QuadraticField(5).gen())
print("DONE")
