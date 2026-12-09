
from sage.all import *
P = 2 * polytopes.cube()
with open(r"D:\sn\winports\build\latte\cube.cdd","w") as f:
    f.write(P.cdd_Hrepresentation())
print(P.cdd_Hrepresentation())
print("vertices:", P.vertices())
