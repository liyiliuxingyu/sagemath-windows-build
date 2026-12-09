from sage.rings.rational_field import QQ
from sage.libs.singular.function import lib, singular_function
lib('primdec.lib')
R=QQ['x,y']; x,y=R.gens()
print('A0', flush=True)
rad = singular_function('radical')
print('rad x2,xy:', rad(R.ideal([x**2,x*y])), flush=True)
print('rad xy:', rad(R.ideal([x*y])), flush=True)
pd = singular_function('primdecGTZ')
print('pd x2,xy:', pd(R.ideal([x**2,x*y])), flush=True)
R3=QQ['x,y,z']; a,b,c=R3.gens()
print('rad x2,xy,z:', rad(R3.ideal([a**2,a*b,c])), flush=True)
