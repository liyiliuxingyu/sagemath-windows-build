
from sage.features.threejs import Threejs
print("threejs feature:", Threejs().is_present())
from sage.plot.plot3d.all import plot3d
P = plot3d(lambda x,y: x^2+y^2, (0,1),(0,1))
print("plot3d:", type(P).__name__)
import tempfile, os
h = os.path.join(tempfile.gettempdir(), "test3d.html")
try:
    P.save(h)
    print("save html ok:", os.path.getsize(h))
except Exception as e:
    print("save html failed:", type(e).__name__, str(e)[:250])
