from sage.libs.lcalc.lcalc_Lfunction import Lfunction_Zeta, Lfunction_from_character
Z = Lfunction_Zeta()
print("zeta(2):", Z.value(2))
from sage.all import DirichletGroup, I
chi = DirichletGroup(5)[1]
L = Lfunction_from_character(chi)
print("L(0.5):", L.value(0.5))
print("L(0.2+0.4i):", L.value(0.2 + 0.4*I))
print("LCALC OK")
