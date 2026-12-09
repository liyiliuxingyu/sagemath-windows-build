from sage.features.coxeter3 import Coxeter3
print("feature:", Coxeter3().is_present())
from sage.libs.coxeter3.coxeter import String, Type
s = String("hello")
print("String:", s, "hash ok:", hash(s) == hash("hello"), "len:", len(s))
t = Type("A")
print("Type:", t)
print("COXETER MODULE OK")
