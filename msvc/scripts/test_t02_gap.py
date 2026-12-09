from sage.libs.gap.libgap import libgap
print("libgap:", libgap(1+2))
print("eval 2^10:", libgap.eval("2^10"))
from sage.all import PermutationGroup, SymmetricGroup, CyclicPermutationGroup
G = PermutationGroup([(1,2,3)])
print("PermutationGroup order:", G.order())
print("SymmetricGroup(5) order:", SymmetricGroup(5).order())
print("cyclic order:", CyclicPermutationGroup(6).order())
print("is_abelian:", G.is_abelian())
print("GAP_OK")
