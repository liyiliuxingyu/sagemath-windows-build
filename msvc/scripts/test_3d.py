
from sage.features.threejs import Threejs
print("threejs feature:", Threejs().is_present())
from sage.env import SAGE_EXTCODE, THREEJS_DIR
print("SAGE_EXTCODE:", SAGE_EXTCODE, "THREEJS_DIR:", THREEJS_DIR)
try:
    from sage.features.tachyon import Tachyon
    print("tachyon feature:", Tachyon().is_present())
except Exception as e:
    print("tachyon feature err:", e)
P = plot3d(lambda x,y: x^2+y^2, (0,1,0,1,0,1))
print("plot3d obj:", type(P).__name__)
import tempfile, os
p = os.path.join(tempfile.gettempdir(), "test3d.png")
try:
    P.save(p)
    print("save png ok:", os.path.getsize(p))
except Exception as e:
    print("save png failed:", type(e).__name__, str(e)[:200])
