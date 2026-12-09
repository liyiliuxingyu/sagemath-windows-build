import subprocess
import sys
import time

import sage.interfaces.process as proc

print("module file:", getattr(proc, "__file__", None))
print("has terminate:", hasattr(proc, "terminate"), "has ContainChildren:", hasattr(proc, "ContainChildren"))

sp = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"])
time.sleep(0.3)
t0 = time.time()
with proc.terminate(sp, interval=0.2):
    print("inside terminate, poll:", sp.poll())
t1 = time.time()
print("exited:", sp.poll() is not None, "elapsed: %.2fs" % (t1 - t0))

sp2 = subprocess.Popen([sys.executable, "-c", "print('hi')"], stdout=subprocess.PIPE)
with proc.terminate(sp2, interval=0.2):
    out = sp2.stdout.readline()
print("fast child ok:", repr(out))

with proc.ContainChildren():
    print("ContainChildren no-op OK")
print("ALL OK")
