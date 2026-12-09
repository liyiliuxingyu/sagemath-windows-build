import faulthandler
faulthandler.enable()
from sage.libs.gap.libgap import libgap
print("libgap start", flush=True)
print("load:", libgap.LoadPackage("Gauss"), flush=True)
print("eval GF2", flush=True)
g = libgap.eval('GF(2)')
print("GF2:", g, flush=True)
print("SparseMatrix...", flush=True)
sm = libgap.eval('SparseMatrix([ [ 0, 1 ], [ 3, 0 ] ] * One( GF(2) ))')
print("sm:", sm, flush=True)
print("IsSparseMatrix:", libgap.eval('IsSparseMatrix(%s)' % sm.name()), flush=True)
print("DONE", flush=True)
