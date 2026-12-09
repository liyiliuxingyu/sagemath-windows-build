from sage.all import SymmetricGroup, PermutationGroup, automorphism_group
G = SymmetricGroup(4)
print("S4 order:", G.order(), flush=True)
A = G.automorphism_group()
print("Aut(S4 order):", A.order(), flush=True)
H = PermutationGroup([(1,2,3),(1,2)])
print("H order:", H.order(), flush=True)
print("H is_abelian:", H.is_abelian(), flush=True)
print("DONE", flush=True)
