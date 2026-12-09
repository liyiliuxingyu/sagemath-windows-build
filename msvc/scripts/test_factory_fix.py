from sage.rings.rational_field import QQ
from sage.libs.singular.function import singular_function
R=QQ['x,y']; x,y=R.gens()
print('factorize x2-1:', singular_function('factorize')(x**2-1))
print('factorize (x2-1)(y2-1):', singular_function('factorize')((x**2-1)*(y**2-1)))
print('radical d:', R.ideal([x**2+y**2-1,x*y-1]).radical())
print('radical c:', R.ideal([x**2-1,y**2-1]).radical())
