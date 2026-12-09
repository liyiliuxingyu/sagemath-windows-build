
import tempfile, os
from sage.plot.plot3d.all import plot3d, sphere, cube
from sage.interfaces.tachyon import Tachyon
print("Tachyon interface ok")
P = plot3d(lambda x,y: x^2+y^2, (0,1),(0,1))
p = os.path.join(tempfile.gettempdir(), "test3d.png")
try:
    P.save(p)
    print("save png ok:", os.path.getsize(p))
except Exception as e:
    print("save png failed:", type(e).__name__, str(e)[:250])
s = sphere((0,0,0), 1, color='red')
p2 = os.path.join(tempfile.gettempdir(), "sphere.png")
try:
    s.save(p2)
    print("sphere png ok:", os.path.getsize(p2))
except Exception as e:
    print("sphere png failed:", type(e).__name__, str(e)[:250])
