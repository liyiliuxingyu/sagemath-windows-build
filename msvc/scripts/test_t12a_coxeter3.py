from sage.combinat.root_system.coxeter_group import CoxeterGroup
G = CoxeterGroup(['A', 3], implementation='coxeter3')
print("high-level CoxeterGroup:", G)
print("type:", type(G))
print("order:", G.order())
print("HIGH LEVEL OK")
