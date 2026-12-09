import sys, faulthandler
faulthandler.enable()
from sage.libs.gap.libgap import libgap
path = sys.argv[1]
print("load:", libgap.LoadPackage("Gauss"), flush=True)
print("testing:", path, flush=True)
res = libgap.eval('Test("%s")' % path.replace("\\", "/"))
print("RESULT:", res, flush=True)
