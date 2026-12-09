import sys
from sage.libs.ecl import ecl_eval
sys.stderr.write("ecl import ok\n"); sys.stderr.flush()
print("eval:", ecl_eval("(+ 1 2)").python())
sys.stderr.write("eval ok\n"); sys.stderr.flush()
ecl_eval("(setf *load-verbose* nil)")
ecl_eval('(require (quote maxima) "D:/sn/winports/maxima_loader.lisp")')
sys.stderr.write("require ok\n"); sys.stderr.flush()
print("in-package:", ecl_eval("(in-package :maxima)").python())
sys.stderr.write("pkg ok\n"); sys.stderr.flush()
print("MAXIMA_REQUIRE_OK")
