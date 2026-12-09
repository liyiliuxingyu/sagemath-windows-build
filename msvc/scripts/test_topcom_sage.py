
import time
from sage.all import *
t0 = time.time()
print("have_TOPCOM:", PointConfiguration._have_TOPCOM(), "probe:", round(time.time()-t0,2))
pc = PointConfiguration([[0,0],[0,1],[1,0],[1,1],[-1,-1]])
print("internal:", pc.triangulate(engine='internal'))
print("topcom:", pc.triangulate(engine='topcom'))
t0 = time.time()
print("topcom time:", round(time.time()-t0,2))
P = polytopes.cube()
print("cube topcom triangles:", len(list(P.triangulate(engine='topcom'))))
print("cube volume topcom:", P.volume(engine='topcom'))
print("cuboctahedron volume topcom:", polytopes.cuboctahedron().volume(engine='topcom'))
print("PP volume internal:", polytopes.cube().polar().volume(engine='internal'))
print("DONE")
