from sage.libs.coxeter3.coxeter import CoxGroup
W = CoxGroup(['A', 5])
print("CoxGroup:", W)
print("rank:", W.rank())
print("order:", W.order())
w = W.from_reduced_word([1,2,1])
print("element:", w)
print("reduced word:", w.reduced_word())

from sage.combinat.root_system.coxeter_group import CoxeterGroup
G = CoxeterGroup(['A', 3], implementation='coxeter3')
print("high-level CoxeterGroup:", G)
print("CoxeterGroup implementation:", type(G))
print("HIGH LEVEL OK")
