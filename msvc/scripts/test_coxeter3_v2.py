from sage.features.coxeter3 import Coxeter3
print("coxeter3 feature:", Coxeter3().is_present())
from sage.libs.coxeter3.coxeter import CoxGroup, String, Type
print("String:", String("hello"), "Type:", Type("A"))
W = CoxGroup(['A', 5])
print("CoxGroup:", W, "rank:", W.rank(), "order:", W.order())
from sage.combinat.root_system.coxeter_group import CoxeterGroup
G = CoxeterGroup(['A', 3], implementation='coxeter3')
print("high-level:", G)
print("coxeter_matrix:", G.coxeter_matrix())
print("COXETER3 v8ac9c OK")
