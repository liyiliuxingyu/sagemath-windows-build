
import time
from sage.all import *
t0 = time.time()
pc = PointConfiguration([[0,0],[0,1],[1,0],[1,1],[-1,-1]])
print("construct time:", round(time.time()-t0, 2))
t0 = time.time()
print("have_TOPCOM:", PointConfiguration._have_TOPCOM(), "probe time:", round(time.time()-t0, 2))
print("triangulate:", pc.triangulate())
print("cube volume:", polytopes.cube().volume())
print("cuboctahedron volume:", polytopes.cuboctahedron().volume())
from sage.interfaces.singular import singular
print("singular 2+3:", singular('2+3'))
print("DONE")
