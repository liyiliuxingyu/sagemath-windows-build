
from sage.all import *
from sage.features.latte import Latte, Latte_count, Latte_integrate
print("Latte feature:", Latte().is_present())
from sage.interfaces.latte import count, integrate
P = 2 * polytopes.cube()
x, y, z = polygen(QQ, 'x, y, z')
print("integrate x^2y^2z^2:", integrate(P.cdd_Hrepresentation(), x**2*y**2*z**2, cdd=True))
print("integrate V-rep poly:", integrate(P.cdd_Vrepresentation(), x**2*y**2*z**2, cdd=True))
C = polytopes.cuboctahedron()
print("cuboctahedron volume:", integrate(C.cdd_Hrepresentation(), cdd=True))
print("cuboctahedron poly:", integrate(C.cdd_Hrepresentation(), '[[3,[2,4,6]],[7,[0, 3, 5]]]', cdd=True))
print("cuboctahedron cone-decompose:", integrate(C.cdd_Hrepresentation(), algorithm='cone-decompose', cdd=True))
print("cuboctahedron count:", count(C.cdd_Vrepresentation(), cdd=True))
Pt = Polyhedron(vertices=[[0,0,0]])
print("single vertex count:", count(Pt.cdd_Hrepresentation(), cdd=True))
print("OK")
