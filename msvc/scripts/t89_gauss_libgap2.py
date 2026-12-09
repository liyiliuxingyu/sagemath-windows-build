import faulthandler
faulthandler.enable()
from sage.libs.gap.libgap import libgap
print("load:", libgap.LoadPackage("Gauss"), flush=True)
sm = libgap.eval('SparseMatrix([ [ 0, 1 ], [ 3, 0 ] ] * One( GF(2) ))')
print("sm:", sm, flush=True)
print("IsSparseMatrix:", libgap.eval('IsSparseMatrix(%s)' % sm.Name()), flush=True)
print("Display:", flush=True)
libgap.eval('Display(%s)' % sm.Name())
print("mul:", libgap.eval('%s * %s' % (sm.Name(), sm.Name())), flush=True)
# GF(5) sparse matrix from gauss01
s5 = libgap.eval('SparseMatrix( 2, 3, [ [ 2 ], [ 1, 3 ] ], [ [ 1 ], [ 3, 2 ] ] * One( GF(5) ) )')
print("s5:", s5, flush=True)
print("eq:", libgap.eval('%s = %s' % (s5.Name(), s5.Name())), flush=True)
# dense gauss functions
print("GaussDense test...", flush=True)
print(libgap.eval('Test("D:/sn/winports/gap/runtime/opt/gap-4.16.1/pkg/gauss/tst/gauss01.tst")'), flush=True)
print("DONE", flush=True)
