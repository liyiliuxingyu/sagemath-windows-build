from sage.rings.rational_field import QQ
from sage.libs.singular.function import lib, singular_function
lib('polylib.lib')
R=QQ['x,y']; x,y=R.gens()
I=R.ideal([x*y])
for name in ['tA','tB','tC']:
    try:
        print(name, '->', singular_function(name)(I), flush=True)
    except Exception as e:
        print(name, 'FAILED:', str(e)[:120], flush=True)
