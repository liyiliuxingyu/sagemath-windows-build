print('X0 start', flush=True)
import sage.all as sage
print('X1 sage ok', flush=True)
# linear algebra via FLINT / matrix backends
from sage.matrix.matrix_space import MatrixSpace
from sage.rings.integer_ring import ZZ
from sage.rings.rational_field import QQ
M = MatrixSpace(ZZ, 3)([[1,2,3],[4,5,6],[7,8,10]])
print('X2 det:', M.det(), flush=True)
print('X3 rank:', M.rank(), flush=True)
N = MatrixSpace(QQ, 2)([[1,2],[3,4]])
print('X4 inv:', N.inverse(), flush=True)
# Singular library function from a .lib file
from sage.libs.singular.function import lib as singular_lib, singular_function
singular_lib('primdec.lib')
print('X5 primdec.lib loaded', flush=True)
R = sage.PolynomialRing(QQ, 'x,y')
x, y = R.gens()
I = R.ideal([x**2 - y**2, x*y])
primdecGTZ = singular_function('primdecGTZ')
pd = primdecGTZ(I)
print('X6 primary decomposition:', pd, flush=True)
# another library function
singular_lib('elim.lib')
elim = singular_function('elim')
print('X7 elim:', elim(I, 1), flush=True)
print('X8 ALL OK', flush=True)
