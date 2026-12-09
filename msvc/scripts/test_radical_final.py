import sage.all as sage
from sage.rings.rational_field import QQ
from sage.libs.singular.function import lib, singular_function
R=QQ['x,y']; x,y=R.gens()
print('rad xy:', R.ideal([x*y]).radical(), flush=True)
print('rad x2xy:', R.ideal([x**2,x*y]).radical(), flush=True)
print('rad dim0 c:', R.ideal([x**2-1,y**2-1]).radical(), flush=True)
print('rad dim0 d:', R.ideal([x**2+y**2-1,x*y-1]).radical(), flush=True)
R3=QQ['x,y,z']; a,b,c=R3.gens()
print('rad x2xy z:', R3.ideal([a**2,a*b,c]).radical(), flush=True)
from sage.rings.finite_rings.finite_field_constructor import GF
F=GF(32003); RF=F['u,v']; u,v=RF.gens()
print('rad GF:', RF.ideal([u**2,u*v]).radical(), flush=True)
from sage.rings.integer_ring import ZZ
RZ=ZZ['x,y']; p,q=RZ.gens()
print('rad ZZ:', RZ.ideal([p**2,p*q]).radical(), flush=True)
print('factorize QQ:', singular_function('factorize')((x**2-1)*(y**2-1)), flush=True)
print('GB:', R.ideal([x**2+y**2-1,x*y-1]).groebner_basis(), flush=True)
lib('primdec.lib')
print('primdec:', singular_function('primdecGTZ')(R.ideal([x**2-y**2,x*y])), flush=True)
print('std:', singular_function('std')(R.ideal([x*y,x**2-y])), flush=True)
A=sage.matrix(QQ,[[1,2],[3,4]])
print('matrix:', A.det(), A.inverse(), flush=True)
E=sage.EllipticCurve([0,0,1,-1,0])
print('elliptic:', E.conductor(), E.rank(), flush=True)
print('FINAL ALL OK', flush=True)
