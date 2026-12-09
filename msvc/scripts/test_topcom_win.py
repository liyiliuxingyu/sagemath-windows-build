
from sage.all import *
print("sage", version())
pc = PointConfiguration([[0,0],[0,1],[1,0],[1,1],[-1,-1]])
print("have_TOPCOM:", PointConfiguration._have_TOPCOM())
tri = pc.triangulate(engine='topcom')
print("topcom triangulation:", tri)
P = polytopes.cube()
print("cube topcom triangulate:", len(list(P.triangulate(engine='topcom'))))
print("cube volume (auto engine):", P.volume())
P2 = polytopes.cuboctahedron()
print("cuboctahedron volume:", P2.volume())
print("cube integrate:", integrate(2*P.cdd_Hrepresentation(), cdd=True) if False else "skip")
print("DONE")
