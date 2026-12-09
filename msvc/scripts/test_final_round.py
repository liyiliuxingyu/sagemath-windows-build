import sage.all as sage
from sage.rings.rational_field import QQ
from sage.libs.singular.function import lib, singular_function
print('T1', flush=True)
R=QQ['x,y']; x,y=R.gens()
print('factorize QQ:', singular_function('factorize')((x**2-1)*(y**2-1)), flush=True)
from sage.rings.finite_rings.finite_field_constructor import GF
F=GF(32003); RF=F['u,v']; u,v=RF.gens()
print('factorize GF:', singular_function('factorize')((u**2-1)*(v**2-1)), flush=True)
lib('primdec.lib')
print('primdecGTZ:', singular_function('primdecGTZ')(R.ideal([x**2-y**2,x*y])), flush=True)
print('T2', flush=True)
print('radical c:', R.ideal([x**2-1,y**2-1]).radical(), flush=True)
print('radical d:', R.ideal([x**2+y**2-1,x*y-1]).radical(), flush=True)
try:
    R.ideal([x**2,x*y]).radical()
except NotImplementedError:
    print('radical dim1: clean NotImplementedError (no crash)', flush=True)
print('GB:', R.ideal([x**2+y**2-1,x*y-1]).groebner_basis(), flush=True)
print('std:', singular_function('std')(R.ideal([x*y,x**2-y])), flush=True)
A=sage.matrix(QQ,[[1,2],[3,4]])
print('matrix:', A.det(), A.inverse(), flush=True)
E=sage.EllipticCurve([0,0,1,-1,0])
print('elliptic:', E.conductor(), E.rank(), flush=True)
print('T999 ALL OK', flush=True)
