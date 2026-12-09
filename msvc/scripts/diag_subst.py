from sage.rings.rational_field import QQ
from sage.libs.singular.function import singular_function
R=QQ['x,y']; x,y=R.gens()
I=R.ideal([x*y])
print('ncols I:', len(I.gens()))
subst = singular_function('subst')
J = subst(I, x, 0)
print('subst:', J)
print('ncols J:', len(J.gens()) if hasattr(J,'gens') else 'n/a')
print('J[1]:', J[0] if not hasattr(J,'gens') else 'skip')
