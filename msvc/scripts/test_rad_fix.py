from sage.rings.rational_field import QQ
print('R0', flush=True)
R=QQ['x,y']; x,y=R.gens()
print('R1', flush=True)
print('radical d:', R.ideal([x**2+y**2-1,x*y-1]).radical(), flush=True)
print('radical c:', R.ideal([x**2-1,y**2-1]).radical(), flush=True)
print('radical a:', R.ideal([x**2,x*y]).radical(), flush=True)
