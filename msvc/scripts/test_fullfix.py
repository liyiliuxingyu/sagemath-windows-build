from sage.rings.rational_field import QQ
from sage.libs.singular.function import lib, singular_function
lib('primdec.lib')
R=QQ['x,y']; x,y=R.gens()
print('F1', flush=True)
print('factorize:', singular_function('factorize')((x**2-1)*(y**2-1)), flush=True)
print('F2', flush=True)
print('rad d:', R.ideal([x**2+y**2-1,x*y-1]).radical(), flush=True)
print('F3', flush=True)
print('rad c:', R.ideal([x**2-1,y**2-1]).radical(), flush=True)
print('F4', flush=True)
print('radlib dim1:', singular_function('radical')(R.ideal([x**2,x*y])), flush=True)
print('F5', flush=True)
print('pd dim1:', singular_function('primdecGTZ')(R.ideal([x**2,x*y])), flush=True)
