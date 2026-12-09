from sage.rings.rational_field import QQ
from sage.libs.singular.function import lib, singular_function
lib('primdec.lib')
R=QQ['x,y']; x,y=R.gens()
print('A1', flush=True)
rad = singular_function('radical')
print('rad x2,xy:', rad(R.ideal([x**2,x*y])), flush=True)
print('A2', flush=True)
print('rad xy:', rad(R.ideal([x*y])), flush=True)
print('A3', flush=True)
R3=QQ['x,y,z']; a,b,c=R3.gens()
print('rad x2,xy,z:', rad(R3.ideal([a**2,a*b,c])), flush=True)
print('A4', flush=True)
