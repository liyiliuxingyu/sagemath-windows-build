
from sage.all import Polyhedron, QQ
from sage.geometry.polyhedron.library import polytopes
S = polytopes.simplex(3)
print("simplex:", S)
print("dim:", S.dim(), "ambient:", S.ambient_dim())
print("vertices:", S.vertices())
print("volume:", S.volume())
P = Polyhedron(vertices=[[0,0,0],[1,0,0],[0,1,0],[0,0,1]])
print("tetra:", P, "volume:", P.volume(), "dim:", P.dim())
print("is_simplex:", P.is_simplex())
