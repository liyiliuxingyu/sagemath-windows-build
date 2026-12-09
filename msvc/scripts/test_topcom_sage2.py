
import traceback
from sage.all import *
from sage.features.topcom import TOPCOMExecutable
try:
    print("exe:", TOPCOMExecutable('points2placingtriang').absolute_filename())
except Exception as e:
    print("exe err:", type(e).__name__, e)
from sage.geometry.triangulation.point_configuration import PointConfiguration as PC
try:
    out = list(PC._TOPCOM_exec('points2placingtriang', '[[0,1],[1,1]]', verbose=True))
    print("exec out:", out)
except Exception:
    traceback.print_exc()
try:
    print("have_TOPCOM:", PC._have_TOPCOM())
except Exception:
    traceback.print_exc()
pc = PC([[0,0],[0,1],[1,0],[1,1],[-1,-1]])
try:
    pc.set_engine('topcom')
    print("pc topcom tri:", pc.triangulate())
except Exception:
    traceback.print_exc()
P = polytopes.cube()
try:
    print("cube topcom tris:", len(list(P.triangulate(engine='topcom'))))
    print("cube volume topcom:", P.volume(engine='topcom'))
    print("cuboctahedron topcom:", polytopes.cuboctahedron().volume(engine='topcom'))
except Exception:
    traceback.print_exc()
print("DONE")
