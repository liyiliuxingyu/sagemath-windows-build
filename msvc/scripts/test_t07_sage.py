import subprocess
import sys
import time

import sage.all  # installs/skips the legacy stubs
import sage.interfaces.process as p

print("module file:", getattr(p, "__file__", None))
print("has terminate:", hasattr(p, "terminate"), "has ContainChildren:", hasattr(p, "ContainChildren"))

from sage.interfaces.process import terminate

sp = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(30)"])
time.sleep(0.3)
t0 = time.time()
with terminate(sp, interval=0.2):
    pass
print("terminated:", sp.poll() is not None, "elapsed %.2fs" % (time.time() - t0))

import sage.misc.cython
print("sage.misc.cython OK")

from sage.geometry.polyhedron.palp_database import PALPreader
polys = list(PALPreader(2))
print("PALPreader(2) count:", len(polys), "first:", polys[0])

print("ALL OK")
